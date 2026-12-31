#!/usr/bin/env python3
"""Minimal GE-235 (+ AAU) emulator for the BASIC 2 BASIC project.

Purpose: run single routines of the Dartmouth BASIC object (BASICCOMPILER.TRU) on test values,
e.g. the number-output routine, the functions, RND.  NOT a complete machine: no I/O, no interrupts,
no decimal mode.  Everything not in the manual is an ASSUMPTION and is listed under ASSUMPTIONS.

Sources (all in data/sources/dartmouth):
  * "235 CPU Reference.pdf" (CPU instructions, VIII-4..VIII-67)
  * "235aau.pdf" (AAU: formats, FLD/FST/FAD/FSU/FMP/FDV, NOX, BAR tests)

ASSUMPTIONS (INFERRED, not stated in the manual pages read)
  A1  memory-reference operands without index tag address bank 0 (13 bits); branches without tag keep the
      bank bits of P; branches/operands with an index tag use (Y + index word bits 5-19) mod 2^15.
  A7  MOV: bits 5-19 of the instruction are a 15-bit source address (no index tag): `mov lab11` in upper code reads the upper bank,
      run-time `ylab` builds a mov with address bits in the tag field (seen: 2430066).
  A8  clock (LAC): steps // 14000 ticks of 1/6 s (the compiler divides by 6 for seconds, adding 3 to round; limit tref = 6*64 ticks = 64 s).
      AAU trap (manual p. 47-48): P saved in word 0o211, branch to 0o205 (overflow), 0o206 (underflow), 0o207 (divide check),
      index group 34 (words 0o210-0o213) while in the routine, restored by the SET TRPMODE that ends it; flag bits 0-4 of 0o211 not stored.
  A2  SPB stores P (address of the SPB itself, 15 bits) into bits 5-19 of the index word; BRU 1,X returns
      to the next instruction.
  A3  BXL/BXH: the assembler stores K as the 2's complement of the operand (bxl 6 -> 0o17772, seen in the object);
      BXL is true when (X(7-19)+Y) mod 2^13 has the sign bit set (X < operand), BXH when it does not (X >= operand).
  A4  truncation (no rounding) everywhere in the AAU: the manual pages read do not mention rounding.
  A5  AAU fixed-point mode is only roughly implemented (not used by the routines tested so far).
  A6  AAU operations on an operand address < 16 are AAU control words (FAD 1 = SET TRPMODE ...).
Word: 20 bits, GE numbering S=0 (msb) .. 19 (lsb) -> python int bit (19 - g).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'gecos'))   # dis235, ge235_table stay with the disassembler
from dis235 import load_tru

M20 = (1 << 20) - 1
SIGN = 1 << 19
MAG = (1 << 19) - 1


def s20(x):
    x &= M20
    return x - (1 << 20) if x & SIGN else x


class Halt(Exception):
    pass


class Stop(Exception):
    """raised when the emulated code reaches a stop address"""


# ---------------------------------------------------------------------------- AAU number helpers
def s9(x):
    x &= 0x1FF
    return x - 512 if x & 0x100 else x


def unpack(ax):
    """40-bit AX -> (exponent, mantissa31 signed).  Mantissa value = M / 2**30 (so normalized 0.5<=|m|<1)"""
    e = s9(ax >> 31)
    sign = (ax >> 19) & 1
    hi = (ax >> 20) & 0x7FF
    lo = ax & 0x7FFFF
    mag = (hi << 19) | lo
    m = mag - (1 << 30) if sign else mag
    return e, m


def pack(e, m31):
    """exponent (int), mantissa 31-bit signed -> 40-bit AX"""
    m31 &= (1 << 31) - 1
    sign = (m31 >> 30) & 1
    mag = m31 & ((1 << 30) - 1)
    hi, lo = mag >> 19, mag & 0x7FFFF
    return ((e & 0x1FF) << 31) | (hi << 20) | (sign << 19) | lo


def illegal(m):
    return m == -(1 << 30)


class Machine:
    def __init__(self, mem=None):
        self.mem = dict(mem or {})
        self.A = self.Q = 0
        self.P = 0
        self.ovf = False
        self.group = 0
        self.AX = self.QX = 0
        self.amode = 'N'          # 'N' normalized, 'U' unnormalized, 'F' fixed
        self.trap = False
        self.ovh = self.unh = self.dck = False
        self.ill = False
        self.ovfa = self.unfa = False   # AAU overflow / underflow indicators
        self.steps = 0
        self.clock_div = 14000    # instructions per clock tick (1/6 s); ~84000 instr/s, INFERRED
        self.trap_enabled = True  # False: SET TRPMODE is ignored (DTSS-Win behaviour, observed)
        self.in_trap = False
        self.exit_pending = False
        self.mov_overlap_safe = set()   # source addresses whose overlapping upward MOV is done as a memmove (DTSS-Win mode)
        self.saved_group = 0
        self.deadline = None      # time.time() limit
        self.stops = set()
        self.warn = {}
        self.trace = None

    # ------------------------------------------------------------------ memory
    def rd(self, a):
        return self.mem.get(a & 0o77777, 0)

    def wr(self, a, v):
        self.mem[a & 0o77777] = v & M20

    def xw(self, tag):                     # address of index word
        return self.group * 4 + tag

    def xr(self, tag):
        return self.rd(self.xw(tag))

    def ea(self, y, tag):
        if tag == 0:
            return y
        return (y + (self.xr(tag) & 0o77777)) & 0o77777

    def warnonce(self, key):
        self.warn[key] = self.warn.get(key, 0) + 1

    # ------------------------------------------------------------------ helpers
    def setA(self, v):
        self.A = v & M20

    def addA(self, v):
        r = s20(self.A) + s20(v)
        if r > MAG or r < -(1 << 19):
            self.ovf = True
        self.A = r & M20

    def dbl(self):
        """39-bit signed A(S,1-19):Q(1-19)"""
        return (s20(self.A) << 19) | (self.Q & MAG)

    def setdbl(self, v):
        """v 39-bit signed; Q sign = A sign"""
        v &= (1 << 39) - 1
        a = (v >> 19) & M20
        if v & (1 << 38):
            a |= 0  # already 20 bit two's complement through the mask below
        # sign extend v to 39 bits then take A = bits 19..38 (20 bits incl. sign)
        sv = v - (1 << 39) if v & (1 << 38) else v
        self.A = (sv >> 19) & M20
        self.Q = (sv & MAG) | (SIGN if sv < 0 else 0)

    # ------------------------------------------------------------------ run
    def run(self, start, stops=(), maxsteps=2000000):
        self.P = start
        self.stops = set(stops)
        while True:
            if self.P in self.stops:
                raise Stop(self.P)
            self.step()
            self.steps += 1
            if self.steps > maxsteps:
                raise Halt('step limit at P=%o' % self.P)
            if self.deadline and not (self.steps & 0x3FFF):
                import time as _t
                if _t.time() > self.deadline:
                    raise Halt('wall-clock timeout at P=%o' % self.P)

    def skip(self, n):
        self.P = (self.P + n) & 0o77777

    def step(self):
        pre = (self.ovh, self.unh, self.dck)
        ep = self.exit_pending
        self._step()
        if ep:
            self.exit_pending = False; self.in_trap = False; self.group = self.saved_group
        if self.trap and not self.in_trap:
            vec = None
            if self.dck and not pre[2]: vec = 0o207
            elif self.ovh and not pre[0]: vec = 0o205
            elif self.unh and not pre[1]: vec = 0o206
            if vec:                                           # AAU trap (manual 235aau p. 47-48)
                fl = (0 << 4) | (int(bool(self.ovf)) << 0)    # KON/TON/carry/decmode not emulated, bit 4 = CPU overflow
                self.wr(0o211, ((int(bool(self.ovf)) << 15) & 0) | (self.P & 0o77777))
                self.in_trap = True; self.saved_group = self.group; self.group = 34
                self.P = vec

    def _step(self):
        P = self.P
        w = self.rd(P)
        if self.trace:
            self.trace(self, P, w)
        op = w >> 15
        tag = (w >> 13) & 3
        y = w & 0o17777
        nxt = (P + 1) & 0o77777
        self.P = nxt
        if op == 0o25:
            return self.general(w, P)
        if op in (0o30, 0o31, 0o32, 0o33, 0o35, 0o36):
            return self.aau_mem(w, op, tag, y)
        if op == 0o00:
            self.setA(self.rd(self.ea(y, tag)))                                   # LDA
        elif op == 0o01:
            self.addA(self.rd(self.ea(y, tag)))                                   # ADD
        elif op == 0o02:
            self.addA(-s20(self.rd(self.ea(y, tag))))                             # SUB
        elif op == 0o03:
            self.wr(self.ea(y, tag), self.A)                                      # STA
        elif op == 0o04:                                                          # BXL
            # object shows K stored as 2's complement of the assembler operand (bxl 6 -> 17772):
            # true (no skip) when (X(7-19) + Y) as 13-bit signed is negative, i.e. X < -Y
            r = ((self.xr(tag) & 0o17777) + y) & 0o17777
            if not (r & 0o10000):
                self.skip(1)
        elif op == 0o05:                                                          # BXH
            r = ((self.xr(tag) & 0o17777) + y) & 0o17777
            if (r & 0o10000):
                self.skip(1)
        elif op == 0o06:                                                          # LDX
            self.wr(self.xw(tag), self.rd(y))
        elif op == 0o07:                                                          # SPB
            self.wr(self.xw(tag), (self.xr(tag) & ~0o77777) | P)
            self.P = (P & 0o60000) | y
        elif op == 0o10:                                                          # DLD
            a = self.ea(y, tag)
            self.A = self.rd(a & ~1) if not a & 1 else self.rd(a)
            self.Q = self.rd(a | 1) if not a & 1 else self.rd(a)
        elif op == 0o11:                                                          # DAD
            a = self.ea(y, tag) & ~1
            r = self.dbl() + ((s20(self.rd(a)) << 19) | (self.rd(a + 1) & MAG))
            if r >= (1 << 38) or r < -(1 << 38):
                self.ovf = True
            self.setdbl(r)
        elif op == 0o12:                                                          # DSU
            a = self.ea(y, tag) & ~1
            r = self.dbl() - ((s20(self.rd(a)) << 19) | (self.rd(a + 1) & MAG))
            if r >= (1 << 38) or r < -(1 << 38):
                self.ovf = True
            self.setdbl(r)
        elif op == 0o13:                                                          # DST
            a = self.ea(y, tag)
            if a & 1:
                self.wr(a, self.A); self.wr(a, self.Q)
            else:
                self.wr(a, self.A); self.wr(a + 1, self.Q)
        elif op == 0o14:                                                          # INX
            self.wr(self.xw(tag), self.xr(tag) + y)
        elif op == 0o15:                                                          # MPY
            self.ovf = False
            r = s20(self.rd(self.ea(y, tag))) * s20(self.Q) + s20(self.A)
            self.setdbl(r)
        elif op == 0o16:                                                          # DVD
            self.ovf = False
            d = s20(self.rd(self.ea(y, tag)))
            D = self.dbl()
            if d == 0:
                self.ovf = True
            else:
                q = abs(D) // abs(d)
                if (D < 0) != (d < 0):
                    q = -q
                r = D - q * d
                if abs(q) > MAG:
                    self.ovf = True
                self.A = q & M20
                self.Q = r & M20
                if D < 0:
                    pass
        elif op == 0o17:                                                          # STX
            self.wr(y, self.xr(tag))
        elif op == 0o20:                                                          # EXT
            self.A = self.A & ~self.rd(self.ea(y, tag)) & M20
        elif op == 0o21:                                                          # CAB
            m = s20(self.rd(self.ea(y, tag))); a = s20(self.A)
            if m == a: self.skip(1)
            elif m < a: self.skip(2)
        elif op == 0o22:                                                          # DCB
            a = self.ea(y, tag) & ~1
            m = (s20(self.rd(a)) << 19) | (self.rd(a + 1) & MAG)
            if m == self.dbl(): self.skip(1)
            elif m < self.dbl(): self.skip(2)
        elif op == 0o23:                                                          # ORY
            a = self.ea(y, tag)
            self.wr(a, self.rd(a) | self.A)
        elif op == 0o24:                                                          # MOV
            n = (-s20(self.Q)) & M20
            n = n if n < (1 << 19) else 0
            dst = self.A & 0o77777
            src = w & 0o77777               # MOV: bits 5-19 are a 15-bit address (no index tag); `mov lab11` reads the upper bank
            self.wr(self.xw(0), (self.xr(0) & ~0o77777) | P)
            rng = range(n - 1, -1, -1) if (src in self.mov_overlap_safe and dst - src > 1 and dst < src + n) else range(n)
            for i in rng:                       # ascending copy: overlapping MOV propagates (the compiler zero-fills with it)
                self.wr(dst + i, self.rd(src + i))
            self.A = 0
        elif op == 0o27:                                                          # STO
            a = self.ea(y, tag)
            self.wr(a, (self.rd(a) & ~0o17777) | (self.A & 0o17777))
        elif op == 0o26:                                                          # BRU
            self.P = self.ea(y, tag) if tag else ((P & 0o60000) | y)
        else:
            raise Halt('unimplemented op %02o at %o word %07o' % (op, P, w))

    # ------------------------------------------------------------------ general group (op 25)
    def general(self, w, P):
        tag = (w >> 13) & 3
        sub = (w >> 11) & 3
        if sub == 1:
            lo = w & 0o7777
            wx = w & ~(3 << 13)
            if wx == 0o2504001: self.A = self.Q                                   # LAQ
            elif wx == 0o2504002: self.A = 0                                      # LDZ
            elif wx == 0o2504004: self.Q = self.A                                 # LQA
            elif wx == 0o2504005: self.A, self.Q = self.Q, self.A                 # XAQ
            elif wx == 0o2504006: self.Q, self.A = self.A, 0                      # MAQ
            elif wx == 0o2504012: pass                                            # NOP
            elif wx == 0o2504022: self.A = 1                                      # LDO
            elif wx == 0o2504032: self.addA(1)                                    # ADO
            elif wx == 0o2504040: self.A = self.A ^ SIGN                          # CHS
            elif wx == 0o2504102: self.A = M20                                    # LMO
            elif wx == 0o2504112: self.addA(-1)                                   # SBO
            elif wx == 0o2504202: self.A = (self.steps // self.clock_div) & M20          # LAC: clock in 1/6 s ticks (INFERRED, see A8)
            elif wx == 0o2504522: self.addA(-s20(self.A) * 2) if False else self.setA(-s20(self.A))   # NEG
            elif (w & 0o7777007) == 0o2506003:                                    # SXG
                self.group = (w >> 4) & 0o37
            elif wx in (0o2506015, 0o2506016): pass                               # SET PST / PBK (interrupts)
            elif wx in (0o2506011, 0o2506012): self.warnonce('decimal/binary mode switch ignored')
            else:
                raise Halt('unimplemented data-transfer word %07o at %o' % (w, P))
            return
        if sub == 2:
            k = (w & 0o37)
            if tag: k = (k + self.xr(tag)) & 0o37
            base = w & ~(3 << 13) & ~0o37
            self.shift(base, k, P, w)
            return
        if sub == 3:
            neg = (w >> 10) & 1
            if (w & 0o1770) == 0:                                                 # internal tests
                i = w & 7
                if i == 0: c = bool(self.A & 1)
                elif i == 1: c = bool(self.A & SIGN)
                elif i == 2: c = (self.A == 0)
                elif i == 3:
                    c = self.ovf
                    if not neg: self.ovf = False
                else: c = False
                if neg: c = not c
                if not c: self.skip(1)
                return
            if (w >> 9) & 1 == 0 and ((w >> 6) & 7) == 7:                         # BAR (AAU)
                nn = w & 0o77
                c = self.aau_test(nn)
                if neg: c = not c
                if not c: self.skip(1)
                return
            c = False                                                             # other controllers: never true
            if neg: c = not c
            if not c: self.skip(1)
            self.warnonce('controller test %07o' % w)
            return
        if sub == 0:
            self.warnonce('I/O word %07o' % w)
            return
        raise Halt('bad op25 word %07o at %o' % (w, P))

    def shift(self, base, k, P, w):
        A, Q = self.A, self.Q
        sa = A & SIGN
        if base == 0o2510000:                                                     # SRA
            v = s20(A) >> k
            self.A = v & M20
        elif base == 0o2512000:                                                   # SLA
            mag = A & MAG
            lost = (mag << k) >> 19
            nm = (mag << k) & MAG
            if lost & ((1 << k) - 1) if k else False:
                self.ovf = True
            self.A = sa | nm
        elif base == 0o2511000:                                                   # SRD
            sv = s20(A)
            comb = ((sv << 19) | (Q & MAG)) >> k
            self.A = (comb >> 19) & M20
            self.Q = (comb & MAG) | sa
        elif base == 0o2512200:                                                   # SLD
            sq = Q & SIGN
            comb = ((A & MAG) << 19) | (Q & MAG)
            sh = comb << k
            if (sh >> 38) != 0:
                self.ovf = True
            sh &= (1 << 38) - 1
            self.A = sq | (sh >> 19)
            self.Q = sq | (sh & MAG)
        elif base == 0o2513000 or base == 0o2513200:                              # NOR / DNO
            dbl = base == 0o2513200
            a = A & MAG
            neg = bool(sa)
            width = 19
            if dbl:
                comb = (a << 19) | (Q & MAG); width = 38
            else:
                comb = a
            R = 0
            top = 1 << (width - 1)
            ones = neg
            while R < width:
                bit = bool(comb & (top >> R))
                if bit != ones: break
                R += 1
            n = min(R, k)
            if dbl:
                sq = Q & SIGN
                sh = (comb << n) & ((1 << 38) - 1)
                self.A = sq | (sh >> 19)
                self.Q = sq | (sh & MAG)
            else:
                self.A = sa | ((comb << n) & MAG) | (0 if not neg else 0)
                if neg:
                    # vacated bits are filled with 0-bits per manual
                    pass
            self.wr(0, (k - n) & 0o37)
        else:
            raise Halt('unimplemented shift %07o at %o' % (w, P))

    # ------------------------------------------------------------------ AAU
    def aau_test(self, nn):
        if nn == 0o20: return True                                                # BAR: AAU always ready
        if nn == 0o21:
            return bool(self.AX & (1 << 39)) if self.amode == 'F' else bool(self.AX & (1 << 19))
        if nn == 0o22: return self.AX == 0
        if nn == 0o23: return self.ovfa
        if nn == 0o24: return self.unfa
        if nn == 0o25:
            c = self.ovh; self.ovh = False if c else self.ovh; return c
        if nn == 0o26:
            c = self.unh; self.unh = False if c else self.unh; return c
        if nn == 0o30: return self.dck
        self.warnonce('BAR %o' % nn); return False

    def aau_ctl(self, w):
        w &= ~(3 << 13)
        if w == 0o3100001:
            self.trap = self.trap_enabled
            if self.in_trap:                                  # exit from the trap routine (manual p. 48): takes effect after the next instruction (bru 0,1 uses group 34)
                self.exit_pending = True
        elif w == 0o3200001: self.trap = False
        elif w == 0o3100010: self.amode = 'N'
        elif w == 0o3200010: self.amode = 'U'
        elif w == 0o3500010: self.amode = 'F'
        elif w == 0o3100002: self.QX, self.AX = self.AX, 0                         # MAQ A
        elif w == 0o3200002: self.QX = self.AX                                     # LQA A
        elif w == 0o3600002: self.AX = self.QX                                     # LAQ A
        elif w == 0o3500002: self.AX, self.QX = self.QX, self.AX                   # XAQA
        elif w == 0o3200005: self.AX = 0                                           # CAX
        elif w == 0o3500005: self.QX = 0                                           # CQX
        elif w == 0o3500004: self.ovh = self.unh = self.dck = self.ill = False; self.ovfa = self.unfa = False   # RIN
        elif w == 0o3100004: self.ovh = False                                      # ROV
        elif w == 0o3200004: self.unh = False                                      # RUN
        elif w == 0o3100005: self.nox()                                            # NOX
        else:
            raise Halt('AAU control %07o' % w)

    def aau_mem(self, w, op, tag, y):
        # control words: operand bits 5-15 zero and tag 0, address 1..15 (A6)
        ww = w & ~(3 << 13)
        if tag == 0 and y < 16 and ww in (0o3100001, 0o3200001, 0o3100010, 0o3200010, 0o3500010, 0o3100002, 0o3200002,
                                        0o3600002, 0o3500002, 0o3200005, 0o3500005, 0o3500004, 0o3100004, 0o3200004,
                                        0o3100005):
            return self.aau_ctl(w)
        a = self.ea(y, tag)
        if op == 0o30:                                                            # FLD
            if a & 1:
                hi = lo = self.rd(a)
            else:
                hi, lo = self.rd(a), self.rd(a + 1)
            self.AX = (hi << 20) | lo
            return
        if op == 0o33:                                                            # FST
            if a & 1:
                self.wr(a, self.AX >> 20); self.wr(a, self.AX & M20)
            else:
                self.wr(a, self.AX >> 20); self.wr(a + 1, self.AX & M20)
            return
        if a & 1:
            hi = lo = self.rd(a)
        else:
            hi, lo = self.rd(a), self.rd(a + 1)
        bx = (hi << 20) | lo
        if self.amode == 'F':
            return self.fixed(op, bx)
        self.fop = op; self.fsave = (self.AX, self.QX)
        {0o31: self.fad, 0o32: self.fsu, 0o35: self.fmp, 0o36: self.fdv}[op](bx)

    # --- floating point core
    def finish(self, E, F, normalize, sticky_overflow=True):
        """F: 61-bit signed integer = mantissa*2**30 (AX mantissa = F>>30); result into AX/QX"""
        if F == 0:
            self.AX = self.QX = 0
            return
        lim = 1 << 60
        if not (-lim < F < lim):          # F == -lim (mantissa -1.0) is the illegal pattern: shift (TESTED on DTSS-Win, B10: -5-3 = -8)
            F >>= 1; E += 1
        if normalize:
            lo, hi = 1 << 59, 1 << 60
            while not ((lo <= F < hi) or (-hi < F <= -lo)):
                F <<= 1; E -= 1
                if E < -300: break
        if E > 255:
            self.ovfa = True; self.ovh = True
            if not self.trap:                  # A9 (INFERRED from DTSS-Win T351, T353, T569..T572): overflow without trap: multiply leaves 0,
                if getattr(self, 'fop', 0o35) == 0o35:   # add, subtract and divide leave the first operand (the dividend) in AX
                    self.AX = self.QX = 0
                else:
                    self.AX, self.QX = self.fsave
                return
        if E < -256 or (E - 30 < -256 and not self.trap and getattr(self, 'fop', 0o35) == 0o35):   # A9: the low word (exponent E-30) must be representable too (T352: 1E-76 -> 0)
            self.unfa = True; self.unh = True
            self.AX = self.QX = 0
            return
        # sign-magnitude result: the high word truncates the magnitude (toward zero), the low word holds the signed rest
        # (TESTED on DTSS-Win, B10: 1E-10-3 prints `-3.`, i.e. -(3-1E-10) is not an exact -3 in AX)
        hi = F >> 30 if F >= 0 else -((-F) >> 30)
        self.AX = pack(E, hi)
        self.QX = pack(E - 30, F - (hi << 30)) if F != (hi << 30) else 0

    def nox(self):
        e, m = unpack(self.AX)
        eq, mq = unpack(self.QX)
        F = (m << 30) + self.QX_low()
        self.finish(e, F, True)

    def QX_low(self):
        e, m = unpack(self.QX)
        return m

    def fad(self, bx, sub=False):
        self.QX = 0
        ea_, ma = unpack(self.AX)
        eb, mb = unpack(bx)
        if sub: mb = -mb
        if illegal(ma) or illegal(mb):
            self.unfa = self.unh = True; self.ill = True
            return
        norm = self.amode == 'N'
        if mb == 0 and (bx & 0) == 0 and mb == 0:
            if ma == 0:
                self.AX = self.QX = 0
                return
            self.finish(ea_, ma << 30, norm); return
        if ma == 0:
            self.finish(eb, mb << 30, norm); return
        Fa, Fb = ma << 30, mb << 30
        if ea_ < eb:
            Fa >>= (eb - ea_); E = eb
        else:
            Fb >>= (ea_ - eb); E = ea_
        F = Fa + Fb
        # the high word is cut in the frame of the larger exponent (magnitude truncated toward zero) BEFORE the normalizing shift, so a bit
        # that falls below its LSB is not recovered (TESTED on DTSS-Win, T1086, T1106..T1121: 2^30-1 prints ...822, 2^30-3 prints ...820)
        Ft = F - (F & ((1 << 30) - 1)) if F >= 0 else -((-F) >> 30 << 30)
        if Ft != 0 and norm and Ft != F:
            self.finish(E, Ft, norm)
            if not (self.AX == 0 and self.QX == 0):
                self.QX = pack(E - 30, F - Ft)
            return
        self.finish(E, F, norm)

    def fsu(self, bx):
        self.fad(bx, True)

    def fmp(self, bx):
        eq, mq = unpack(self.QX)
        eb, mb = unpack(bx)
        if illegal(mq) or illegal(mb):
            self.unfa = self.unh = True; self.ill = True
            return
        if mq == 0 or mb == 0:
            self.AX = self.QX = 0
            return
        self.finish(eq + eb, mq * mb, self.amode == 'N')

    def fdv(self, bx):
        ea_, ma = unpack(self.AX)
        eb, mb = unpack(bx)
        F = (ma << 30) + self.QX_low()
        if illegal(ma) or illegal(mb):
            self.unfa = self.unh = True; self.ill = True
            return
        if mb == 0:
            self.dck = True
            if not self.trap: self.ovfa = True; self.ovh = True
            return
        E = ea_ - eb
        # dividend D = F/2**60, divisor B = mb/2**30; need |D| < |B|
        if abs(F) >= abs(mb) << 30:
            F >>= 1; E += 1
            if abs(F) >= abs(mb) << 30:
                self.dck = True
                if not self.trap: self.ovfa = True; self.ovh = True
                return
        if F == 0:
            self.AX = self.QX = 0
            return
        q = abs(F) // abs(mb)
        if (F < 0) != (mb < 0): q = -q
        r = F - q * mb
        self.QX = pack(ea_ - 30, ((1 << 30) if F < 0 else 0) | (r & ((1 << 30) - 1)))
        # normalize quotient in AX only (remainder is not part of the result)
        Fq = q << 30
        if Fq == 0:
            self.AX = self.QX = 0; return
        self.finish(E, Fq, self.amode == 'N')

    # --- double precision fixed point (A5): 38 information bits, sign in bit 0, bit 20 copies the sign
    @staticmethod
    def fxv(ax):
        return s20(ax >> 20) * (1 << 19) + (ax & 0x7FFFF)

    @staticmethod
    def fxm(v):
        sg = 1 if v < 0 else 0
        return (((v >> 19) & M20) << 20) | (sg << 19) | (v & 0x7FFFF)

    def fixed(self, op, bx):
        lim = 1 << 38
        a, b = self.fxv(self.AX), self.fxv(bx)
        if op in (0o31, 0o32):
            r = a + b if op == 0o31 else a - b
            if r >= lim: self.ovfa = True; self.ovh = True
            elif r < -lim: self.unfa = True; self.unh = True
            self.AX = self.fxm(((r + lim) % (2 * lim)) - lim)
        elif op == 0o35:
            q = self.fxv(self.QX)
            p = q * b
            self.AX = self.fxm(p >> 38)
            lo = p & (lim - 1)
            self.QX = ((((lo >> 19) | (M20 if p < 0 else 0) & ~0x7FFFF) & M20) << 20) | ((1 << 19) if p < 0 else 0) | (lo & 0x7FFFF)
        elif op == 0o36:
            hi = self.fxv(self.AX)
            lo = self.fxv(self.QX) & (lim - 1)
            if b == 0 or abs(hi) >= abs(b):
                self.dck = True
                if not self.trap: self.ovfa = True; self.ovh = True
                return
            D = (abs(hi) << 38) + lo if hi >= 0 else -((abs(hi) << 38) - lo) if False else hi * lim + lo
            qt = abs(D) // abs(b)
            if (D < 0) != (b < 0): qt = -qt
            r = D - qt * b
            self.AX = self.fxm(qt)
            self.QX = self.fxm(r)


def load(path):
    mem, notes = load_tru(path)
    return Machine(mem)


# ---------------------------------------------------------------------------- float conversion helpers (tests)
def f2ax(x):
    """python float -> (hi, lo) words (normalized, truncated)"""
    import math
    if x == 0:
        return 0, 0
    m, e = math.frexp(x)               # x = m*2**e, 0.5<=|m|<1
    M = int(m * (1 << 30)) if m > 0 else -int(-m * (1 << 30))
    if x < 0 and M > -(1 << 29):
        M = -(1 << 29) if M > -(1 << 29) else M
    ax = pack(e, M)
    return (ax >> 20) & M20, ax & M20


def ax2f(hi, lo):
    ax = ((hi & M20) << 20) | (lo & M20)
    e, m = unpack(ax)
    return m / float(1 << 30) * 2.0 ** e


if __name__ == '__main__':
    # self test of float packing
    for v in (1.0, -1.0, 0.5, 3.14159, -0.001, 12345.678):
        h, l = f2ax(v)
        print(v, '%07o %07o' % (h, l), ax2f(h, l))
