"""emu_z80.py - a small Z80 emulator, reusable for any Z80 machine.

Written during the ZX80 ROM analysis (28/11/2026). Pure Python 3, no dependencies.
Like emu6502.py, the core knows nothing of any machine: ROM areas, port I/O and stop
addresses are plugged in from outside.

    cpu = Z80(pc=0, rom_ranges=[(0x0000, 0x0FFF)], io_in=f(cpu, port16), io_out=f(cpu, port16, value),
              stop_at={0x0283})
    cpu.load(0x4000, bytes_or_list)
    cpu.run(max_steps)          # 'stop:XXXX' | 'halt' | 'timeout'
    cpu.step()                  # executes one instruction, returns its mnemonic-less text: the address it started at

What is implemented: the documented instruction set (main, CB, ED, DD/FD with IX/IY and DDCB/FDCB), with all
flags including the undocumented bits 3 and 5 for the ALU, plus the undocumented halves IXH/IXL/IYH/IYL.
What is NOT: cycle timing (``cpu.tstates`` is an approximation), the refresh register beyond a plain counter,
wait states, undocumented opcodes other than the index halves, SLL's carry quirks tested only lightly,
interrupts other than ``interrupt()`` (maskable, modes 0/1/2) and ``nmi()``.
All facts obtained with it are INFERRED until checked on a real machine or a reference emulator
(EightyOne, MAME, ...).
"""

S, Z, Y, H, X, PV, N, C = 0x80, 0x40, 0x20, 0x10, 0x08, 0x04, 0x02, 0x01

PARITY = [1 if bin(i).count("1") % 2 == 0 else 0 for i in range(256)]


class IllegalOpcode(Exception):
    pass


class Z80:
    def __init__(self, pc=0, rom_ranges=(), io_in=None, io_out=None, stop_at=()):
        self.mem = bytearray(65536)
        self.rom_ranges = list(rom_ranges)
        self.io_in = io_in or (lambda cpu, port: 0xFF)
        self.io_out = io_out or (lambda cpu, port, value: None)
        self.stop_at = set(stop_at)
        self.a = self.f = self.b = self.c = self.d = self.e = self.h = self.l = 0
        self.a2 = self.f2 = self.b2 = self.c2 = self.d2 = self.e2 = self.h2 = self.l2 = 0
        self.ix = self.iy = 0
        self.sp = 0xFFFF
        self.pc = pc
        self.i = self.r = 0
        self.iff1 = self.iff2 = False
        self.im = 0
        self.halted = False
        self.tstates = 0
        self.steps = 0

    # ---- memory -----------------------------------------------------------------
    def load(self, addr, data):
        for k, v in enumerate(data):
            self.mem[(addr + k) & 0xFFFF] = v

    def rb(self, addr):
        return self.mem[addr & 0xFFFF]

    def wb(self, addr, v):
        addr &= 0xFFFF
        for lo, hi in self.rom_ranges:
            if lo <= addr <= hi:
                return
        self.mem[addr] = v & 0xFF

    def rw(self, addr):
        return self.rb(addr) | self.rb(addr + 1) << 8

    def ww(self, addr, v):
        self.wb(addr, v & 0xFF)
        self.wb(addr + 1, v >> 8)

    def fetch(self):
        v = self.mem[self.pc]
        self.pc = (self.pc + 1) & 0xFFFF
        return v

    def fetch16(self):
        lo = self.fetch()
        return lo | self.fetch() << 8

    def push(self, v):
        self.sp = (self.sp - 2) & 0xFFFF
        self.ww(self.sp, v)

    def pop(self):
        v = self.rw(self.sp)
        self.sp = (self.sp + 2) & 0xFFFF
        return v

    # ---- register pairs ---------------------------------------------------------
    @property
    def bc(self): return self.b << 8 | self.c
    @bc.setter
    def bc(self, v): self.b, self.c = (v >> 8) & 255, v & 255
    @property
    def de(self): return self.d << 8 | self.e
    @de.setter
    def de(self, v): self.d, self.e = (v >> 8) & 255, v & 255
    @property
    def hl(self): return self.h << 8 | self.l
    @hl.setter
    def hl(self, v): self.h, self.l = (v >> 8) & 255, v & 255
    @property
    def af(self): return self.a << 8 | self.f
    @af.setter
    def af(self, v): self.a, self.f = (v >> 8) & 255, v & 255

    # 8-bit register by number 0..7 = B C D E H L (HL) A ; the index prefix replaces H/L by the halves of IX/IY
    def get8(self, n, idx=None, d=0):
        if n == 6:
            return self.rb((self.hl if idx is None else (idx + d)) & 0xFFFF)
        if idx is not None and n in (4, 5):
            return (idx >> 8 if n == 4 else idx) & 255
        return (self.b, self.c, self.d, self.e, self.h, self.l, 0, self.a)[n]

    def set8(self, n, v, idx=None, d=0):
        v &= 255
        if n == 6:
            self.wb((self.hl if idx is None else (idx + d)) & 0xFFFF, v)
        elif idx is not None and n in (4, 5):
            return ("ix_h" if n == 4 else "ix_l")      # caller handles it (see _set_index_half)
        elif n == 0: self.b = v
        elif n == 1: self.c = v
        elif n == 2: self.d = v
        elif n == 3: self.e = v
        elif n == 4: self.h = v
        elif n == 5: self.l = v
        else: self.a = v

    def rp(self, n, idxreg=None):      # 0 BC 1 DE 2 HL/IX/IY 3 SP
        return (self.bc, self.de, self.hl if idxreg is None else idxreg, self.sp)[n]

    def set_rp(self, n, v, which=None):
        v &= 0xFFFF
        if n == 0: self.bc = v
        elif n == 1: self.de = v
        elif n == 2:
            if which is None: self.hl = v
            elif which == "ix": self.ix = v
            else: self.iy = v
        else: self.sp = v

    def rp2(self, n, idxreg=None):     # PUSH/POP: BC DE HL AF
        return (self.bc, self.de, self.hl if idxreg is None else idxreg, self.af)[n]

    # ---- flags / ALU ------------------------------------------------------------
    def cond(self, n):
        f = self.f
        return (not f & Z, bool(f & Z), not f & C, bool(f & C), not f & PV, bool(f & PV), not f & S, bool(f & S))[n]

    def alu(self, op, v):
        a = self.a
        if op in (0, 1, 2, 3, 7):      # ADD ADC SUB SBC CP
            carry = (self.f & C) if op in (1, 3) else 0
            if op in (0, 1):
                r = a + v + carry
                half = ((a & 15) + (v & 15) + carry) > 15
                ov = (~(a ^ v) & (a ^ r) & 0x80) != 0
                fl = (r > 255) * C
            else:
                r = a - v - carry
                half = ((a & 15) - (v & 15) - carry) < 0
                ov = ((a ^ v) & (a ^ r) & 0x80) != 0
                fl = (r < 0) * C | N
            res = r & 255
            self.f = fl | (res & (S | Y | X) if op != 7 else (res & S) | (v & (Y | X))) | (not res) * Z | half * H | ov * PV
            if op != 7:
                self.a = res
        else:
            if op == 4: res = a & v; fl = H
            elif op == 5: res = a ^ v; fl = 0
            else: res = a | v; fl = 0
            self.a = res
            self.f = fl | (res & (S | Y | X)) | (not res) * Z | PARITY[res] * PV

    def inc8(self, v):
        r = (v + 1) & 255
        self.f = (self.f & C) | (r & (S | Y | X)) | (not r) * Z | ((v & 15) == 15) * H | (v == 0x7F) * PV
        return r

    def dec8(self, v):
        r = (v - 1) & 255
        self.f = (self.f & C) | N | (r & (S | Y | X)) | (not r) * Z | ((v & 15) == 0) * H | (v == 0x80) * PV
        return r

    def add16(self, a, b, carry=0, sub=False):
        if sub:
            r = a - b - carry
            half = ((a & 0xFFF) - (b & 0xFFF) - carry) < 0
            ov = ((a ^ b) & (a ^ r) & 0x8000) != 0
        else:
            r = a + b + carry
            half = ((a & 0xFFF) + (b & 0xFFF) + carry) > 0xFFF
            ov = (~(a ^ b) & (a ^ r) & 0x8000) != 0
        res = r & 0xFFFF
        return res, half, ov, (r > 0xFFFF if not sub else r < 0)

    def rot(self, op, v):
        c = self.f & C
        if op == 0: r = ((v << 1) | (v >> 7)) & 255; nc = v >> 7           # RLC
        elif op == 1: r = ((v >> 1) | (v << 7)) & 255; nc = v & 1          # RRC
        elif op == 2: r = ((v << 1) | c) & 255; nc = v >> 7                # RL
        elif op == 3: r = ((v >> 1) | (c << 7)) & 255; nc = v & 1          # RR
        elif op == 4: r = (v << 1) & 255; nc = v >> 7                      # SLA
        elif op == 5: r = (v >> 1) | (v & 0x80); nc = v & 1                # SRA
        elif op == 6: r = ((v << 1) | 1) & 255; nc = v >> 7                # SLL (undocumented)
        else: r = v >> 1; nc = v & 1                                       # SRL
        self.f = nc | (r & (S | Y | X)) | (not r) * Z | PARITY[r] * PV
        return r

    # ---- execution --------------------------------------------------------------
    def step(self):
        start = self.pc
        self.steps += 1
        if self.halted:
            return start
        self.r = (self.r + 1) & 0x7F
        op = self.fetch()
        if op in (0xDD, 0xFD):
            self.index_op(op)
        elif op == 0xCB:
            self.cb_op(None, 0)
        elif op == 0xED:
            self.ed_op()
        else:
            self.main_op(op, None)
        self.tstates += 4
        return start

    def run(self, max_steps=1000000):
        for _ in range(max_steps):
            if self.pc in self.stop_at:
                return "stop:%04X" % self.pc
            if self.halted:
                return "halt"
            self.step()
        return "timeout"

    def jr(self, take):
        d = self.fetch()
        if take:
            self.pc = (self.pc + (d - 256 if d > 127 else d)) & 0xFFFF

    def main_op(self, op, idx):
        """idx = None or 'ix'/'iy' (prefix DD/FD: HL -> index register, (HL) -> (index+d))."""
        x, y, z = op >> 6, (op >> 3) & 7, op & 7
        p, q = y >> 1, y & 1
        ireg = None if idx is None else (self.ix if idx == "ix" else self.iy)

        def disp():
            if idx is None:
                return 0
            d = self.fetch()
            return d - 256 if d > 127 else d

        def g(n, d=0):
            if n == 6:
                return self.rb(((self.hl if idx is None else ireg) + d) & 0xFFFF)
            if idx is not None and n in (4, 5):
                return (ireg >> 8) & 255 if n == 4 else ireg & 255
            return (self.b, self.c, self.d, self.e, self.h, self.l, 0, self.a)[n]

        def s(n, v, d=0):
            v &= 255
            if n == 6:
                self.wb(((self.hl if idx is None else ireg) + d) & 0xFFFF, v)
            elif idx is not None and n in (4, 5):
                new = (ireg & 0x00FF | v << 8) if n == 4 else (ireg & 0xFF00 | v)
                if idx == "ix": self.ix = new
                else: self.iy = new
            else:
                self.set8(n, v)

        def getrp(n):
            return ireg if (n == 2 and idx is not None) else self.rp(n)

        def setrp(n, v):
            self.set_rp(n, v, idx if n == 2 else None)

        if x == 1:
            if op == 0x76:
                self.halted = True
                return
            if y == 6 or z == 6:      # a memory operand: the other register is the plain one
                d = disp()
                if y == 6:
                    self.wb(((self.hl if idx is None else ireg) + d) & 0xFFFF, self.get8(z))
                else:
                    self.set8(y, self.rb(((self.hl if idx is None else ireg) + d) & 0xFFFF))
            else:
                s(y, g(z))
        elif x == 2:
            d = disp() if z == 6 else 0
            self.alu(y, g(z, d))
        elif x == 0:
            if z == 0:
                if y == 0: pass
                elif y == 1:
                    self.a, self.a2 = self.a2, self.a
                    self.f, self.f2 = self.f2, self.f
                elif y == 2:
                    self.b = (self.b - 1) & 255
                    self.jr(self.b != 0)
                elif y == 3: self.jr(True)
                else: self.jr(self.cond(y - 4))
            elif z == 1:
                if q == 0:
                    setrp(p, self.fetch16())
                else:
                    res, half, ov, cy = self.add16(getrp(2), getrp(p))
                    self.f = (self.f & (S | Z | PV)) | (res >> 8 & (Y | X)) | half * H | cy * C
                    setrp(2, res)
            elif z == 2:
                if q == 0:
                    if p == 0: self.wb(self.bc, self.a)
                    elif p == 1: self.wb(self.de, self.a)
                    elif p == 2: self.ww(self.fetch16(), getrp(2))
                    else: self.wb(self.fetch16(), self.a)
                else:
                    if p == 0: self.a = self.rb(self.bc)
                    elif p == 1: self.a = self.rb(self.de)
                    elif p == 2: setrp(2, self.rw(self.fetch16()))
                    else: self.a = self.rb(self.fetch16())
            elif z == 3:
                setrp(p, getrp(p) + (1 if q == 0 else -1))
            elif z == 4:
                d = disp() if y == 6 else 0
                s(y, self.inc8(g(y, d)), d)
            elif z == 5:
                d = disp() if y == 6 else 0
                s(y, self.dec8(g(y, d)), d)
            elif z == 6:
                d = disp() if y == 6 else 0
                s(y, self.fetch(), d)
            else:
                a = self.a
                if y == 0:
                    self.a = ((a << 1) | (a >> 7)) & 255; self.f = (self.f & (S | Z | PV)) | (self.a & (Y | X)) | (a >> 7)
                elif y == 1:
                    self.a = ((a >> 1) | (a << 7)) & 255; self.f = (self.f & (S | Z | PV)) | (self.a & (Y | X)) | (a & 1)
                elif y == 2:
                    self.a = ((a << 1) | (self.f & C)) & 255; self.f = (self.f & (S | Z | PV)) | (self.a & (Y | X)) | (a >> 7)
                elif y == 3:
                    self.a = ((a >> 1) | ((self.f & C) << 7)) & 255; self.f = (self.f & (S | Z | PV)) | (self.a & (Y | X)) | (a & 1)
                elif y == 4: self.daa()
                elif y == 5:
                    self.a = a ^ 255; self.f = (self.f & (S | Z | PV | C)) | H | N | (self.a & (Y | X))
                elif y == 6:
                    self.f = (self.f & (S | Z | PV)) | C | (a & (Y | X))
                else:
                    self.f = (self.f & (S | Z | PV)) | ((self.f & C) << 4) | (a & (Y | X)) | (not self.f & C) * C
        else:       # x == 3
            if z == 0:
                if self.cond(y): self.pc = self.pop()
            elif z == 1:
                if q == 0:
                    v = self.pop()
                    if p == 3: self.af = v
                    elif p == 2 and idx is not None:
                        if idx == "ix": self.ix = v
                        else: self.iy = v
                    else: self.set_rp(p, v)
                else:
                    if p == 0: self.pc = self.pop()
                    elif p == 1:
                        self.b, self.b2 = self.b2, self.b; self.c, self.c2 = self.c2, self.c
                        self.d, self.d2 = self.d2, self.d; self.e, self.e2 = self.e2, self.e
                        self.h, self.h2 = self.h2, self.h; self.l, self.l2 = self.l2, self.l
                    elif p == 2: self.pc = ireg if idx is not None else self.hl
                    else: self.sp = ireg if idx is not None else self.hl
            elif z == 2:
                addr = self.fetch16()
                if self.cond(y): self.pc = addr
            elif z == 3:
                if y == 0: self.pc = self.fetch16()
                elif y == 2:
                    port = self.fetch() | self.a << 8
                    self.io_out(self, port, self.a)
                elif y == 3:
                    self.a = self.io_in(self, self.fetch() | self.a << 8) & 255
                elif y == 4:
                    v = self.rw(self.sp)
                    self.ww(self.sp, ireg if idx is not None else self.hl)
                    if idx is None: self.hl = v
                    elif idx == "ix": self.ix = v
                    else: self.iy = v
                elif y == 5: self.de, self.h, self.l = self.hl, self.d, self.e
                elif y == 6: self.iff1 = self.iff2 = False
                elif y == 7: self.iff1 = self.iff2 = True
                else: raise IllegalOpcode("%02X at %04X" % (op, self.pc - 1))
            elif z == 4:
                addr = self.fetch16()
                if self.cond(y):
                    self.push(self.pc); self.pc = addr
            elif z == 5:
                if q == 0:
                    self.push(self.af if p == 3 else (ireg if (p == 2 and idx is not None) else self.rp(p)))
                elif p == 0:
                    addr = self.fetch16(); self.push(self.pc); self.pc = addr
                else:
                    raise IllegalOpcode("%02X at %04X" % (op, self.pc - 1))
            elif z == 6:
                self.alu(y, self.fetch())
            else:
                self.push(self.pc); self.pc = y * 8

    def daa(self):
        a, f = self.a, self.f
        corr = 0
        cy = f & C
        if (f & H) or (a & 15) > 9: corr |= 6
        if cy or a > 0x99: corr |= 0x60; cy = C
        if f & N:
            res = (a - corr) & 255; half = (f & H) and (a & 15) < 6
        else:
            res = (a + corr) & 255; half = (a & 15) > 9
        self.a = res
        self.f = (res & (S | Y | X)) | (not res) * Z | PARITY[res] * PV | (f & N) | cy | bool(half) * H

    def index_op(self, prefix):
        idx = "ix" if prefix == 0xDD else "iy"
        op = self.fetch()
        if op == 0xCB:
            ireg = self.ix if idx == "ix" else self.iy
            d = self.fetch(); d = d - 256 if d > 127 else d
            self.cb_op(idx, d, indexed_fetch=True)
        elif op in (0xDD, 0xFD):
            self.pc = (self.pc - 1) & 0xFFFF       # a repeated prefix: the last one wins
        elif op == 0xED:
            self.ed_op()
        else:
            self.main_op(op, idx)

    def cb_op(self, idx, d, indexed_fetch=False):
        op = self.fetch()
        x, y, z = op >> 6, (op >> 3) & 7, op & 7
        if idx is not None:
            ireg = self.ix if idx == "ix" else self.iy
            addr = (ireg + d) & 0xFFFF
            v = self.rb(addr)
        else:
            addr = None
            v = self.get8(z)
        if x == 0:
            r = self.rot(y, v)
        elif x == 1:
            bit = v & (1 << y)
            src = (addr >> 8) if idx is not None else v
            self.f = (self.f & C) | H | (not bit) * (Z | PV) | (bit & S) | (src & (Y | X))
            return
        elif x == 2:
            r = v & ~(1 << y) & 255
        else:
            r = v | (1 << y)
        if idx is not None:
            self.wb(addr, r)
            if z != 6:
                self.set8(z, r)       # undocumented: the result is also copied to the register
        else:
            self.set8(z, r)

    def ed_op(self):
        op = self.fetch()
        x, y, z = op >> 6, (op >> 3) & 7, op & 7
        p, q = y >> 1, y & 1
        if x == 1:
            if z == 0:
                v = self.io_in(self, self.bc) & 255
                if y != 6: self.set8(y, v)
                self.f = (self.f & C) | (v & (S | Y | X)) | (not v) * Z | PARITY[v] * PV
            elif z == 1:
                self.io_out(self, self.bc, 0 if y == 6 else self.get8(y))
            elif z == 2:
                res, half, ov, cy = self.add16(self.hl, self.rp(p), self.f & C, sub=(q == 0))
                self.f = (res >> 8 & (S | Y | X)) | (not res) * Z | half * H | ov * PV | (q == 0) * N | cy * C
                self.hl = res
            elif z == 3:
                addr = self.fetch16()
                if q == 0: self.ww(addr, self.rp(p))
                else: self.set_rp(p, self.rw(addr))
            elif z == 4:
                a = self.a
                r = (-a) & 255
                self.f = (r & (S | Y | X)) | (not r) * Z | ((a & 15) != 0) * H | (a == 0x80) * PV | N | (a != 0) * C
                self.a = r
            elif z == 5:
                self.pc = self.pop(); self.iff1 = self.iff2
            elif z == 6:
                self.im = (0, 0, 1, 2, 0, 0, 1, 2)[y]
            else:
                if y == 0: self.i = self.a
                elif y == 1: self.r = self.a
                elif y == 2 or y == 3:
                    self.a = self.i if y == 2 else self.r
                    self.f = (self.f & C) | (self.a & (S | Y | X)) | (not self.a) * Z | self.iff2 * PV
                elif y == 4 or y == 5:         # RRD / RLD
                    m = self.rb(self.hl)
                    if y == 4:
                        self.wb(self.hl, (self.a << 4 | m >> 4) & 255); self.a = (self.a & 0xF0) | (m & 15)
                    else:
                        self.wb(self.hl, (m << 4 | self.a & 15) & 255); self.a = (self.a & 0xF0) | (m >> 4)
                    self.f = (self.f & C) | (self.a & (S | Y | X)) | (not self.a) * Z | PARITY[self.a] * PV
        elif x == 2 and z <= 3 and y >= 4:
            self.block(y, z)
        else:
            raise IllegalOpcode("ED %02X at %04X" % (op, self.pc - 2))

    def block(self, y, z):
        inc = 1 if y in (4, 6) else -1
        repeat = y >= 6
        if z == 0:              # LDI LDD LDIR LDDR
            v = self.rb(self.hl); self.wb(self.de, v)
            self.hl += inc; self.de += inc; self.bc = (self.bc - 1) & 0xFFFF
            n = (v + self.a) & 255
            self.f = (self.f & (S | Z | C)) | (n & X) | ((n << 4) & Y) | (self.bc != 0) * PV
            if repeat and self.bc != 0: self.pc = (self.pc - 2) & 0xFFFF
        elif z == 1:            # CPI CPD CPIR CPDR
            v = self.rb(self.hl); r = (self.a - v) & 255
            half = (self.a & 15) < (v & 15)
            self.hl += inc; self.bc = (self.bc - 1) & 0xFFFF
            n = r - half
            self.f = (self.f & C) | N | (r & S) | (not r) * Z | half * H | (self.bc != 0) * PV | (n & X) | ((n << 4) & Y)
            if repeat and self.bc != 0 and r != 0: self.pc = (self.pc - 2) & 0xFFFF
        elif z == 2:            # INI IND INIR INDR
            self.wb(self.hl, self.io_in(self, self.bc) & 255)
            self.hl += inc; self.b = (self.b - 1) & 255
            self.f = (self.f & C) | N | (not self.b) * Z | (self.b & S)
            if repeat and self.b != 0: self.pc = (self.pc - 2) & 0xFFFF
        else:                   # OUTI OUTD OTIR OTDR
            self.b = (self.b - 1) & 255
            self.io_out(self, self.bc, self.rb(self.hl))
            self.hl += inc
            self.f = (self.f & C) | N | (not self.b) * Z | (self.b & S)
            if repeat and self.b != 0: self.pc = (self.pc - 2) & 0xFFFF

    # ---- interrupts -------------------------------------------------------------
    def interrupt(self, data=0xFF):
        """Maskable interrupt; returns True if accepted."""
        if not self.iff1:
            return False
        self.halted = False
        self.iff1 = self.iff2 = False
        self.push(self.pc)
        if self.im == 2:
            self.pc = self.rw(self.i << 8 | (data & 0xFE))
        elif self.im == 1:
            self.pc = 0x38
        else:
            self.pc = 0x38         # IM 0 with RST 38 on the bus (the usual case)
        return True

    def nmi(self):
        self.halted = False
        self.iff2 = self.iff1
        self.iff1 = False
        self.push(self.pc)
        self.pc = 0x66
