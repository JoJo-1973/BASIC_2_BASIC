"""RCA CDP1802 CPU for the emulator framework (documented instruction set, no 1804/1805 extensions).

Timing: every instruction takes 2 machine cycles, the long branches and skips (C0-CF) take 3;
accepting an interrupt takes 1 (the S3 cycle). The cycle counter is the machine cycle
(8 clock pulses). DMA is not modelled here: a device that steals cycles adds them with
`steal(n)`.

Short branches replace the low byte of R(P) with the offset; the high byte is the one of the
offset byte itself (page of the offset), not of the next instruction.

Hooks (all optional):
  bus                 object with rd(addr) and wr(addr, value)
  port_out[n](v)      OUT n (n = 1..7), called with the byte at M(R(X))
  port_in[n]() -> v   INP n (n = 1..7), the byte is stored at M(R(X)) and in D
  ef[i]() -> 0/1      external flags EF1..EF4 (index 0..3), 1 = the branch B(i+1) is taken
  q_hook(q)           called when Q changes
  trace_hook(rec)     see core.contract.TraceRecord
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from core.contract import CPUBase, TraceRecord  # noqa: E402


class CDP1802(CPUBase):
    ISA = '1802'

    def __init__(self, bus):
        self.bus = bus
        self.port_out = {}
        self.port_in = {}
        self.ef = [None] * 4
        self.q_hook = None
        self.breakpoints = set()
        self.trace_hook = None
        self.irq_pending = False
        self.reset()

    # ---- state ----
    def reset(self):
        self.R = [0] * 16
        self.D = 0
        self.DF = 0
        self.P = 0
        self.X = 0
        self.T = 0
        self.Q = 0
        self.IE = 1
        self.halted = False
        self.cycles = 0
        self.insns = 0
        self._ea = None
        self._mv = None

    @property
    def pc(self):
        return self.R[self.P]

    def regs(self):
        d = {'D': self.D, 'DF': self.DF, 'P': self.P, 'X': self.X, 'T': self.T,
             'Q': self.Q, 'IE': self.IE}
        for i, v in enumerate(self.R):
            d['R%X' % i] = v
        return d

    def steal(self, n):
        """Cycles taken from the CPU by a DMA device."""
        self.cycles += n

    # ---- helpers ----
    def _ef(self, i):
        f = self.ef[i]
        return 1 if (f and f()) else 0

    def _setq(self, v):
        if v != self.Q:
            self.Q = v
            if self.q_hook:
                self.q_hook(v)

    def irq(self):
        self.irq_pending = True

    def _take_irq(self):
        self.T = (self.X << 4) | self.P
        self.X = 2
        self.P = 1
        self.IE = 0
        self.irq_pending = False
        self.cycles += 1

    # ---- execution ----
    def step(self):
        """Execute one instruction; returns the cycles used (None when halted in IDL without irq)."""
        if self.irq_pending and self.IE:
            c0 = self.cycles
            self._take_irq()
            self.halted = False
            return self.cycles - c0
        if self.halted:
            return None
        bus = self.bus
        R = self.R
        rd = bus.rd
        pc0 = R[self.P]
        op = rd(pc0)
        R[self.P] = (pc0 + 1) & 0xFFFF
        hi, n = op >> 4, op & 15
        cyc = 2
        ea = None
        mv = None
        operand = ()
        if op == 0x00:                                   # IDL
            self.halted = True
        elif hi == 0:                                    # LDN
            ea = R[n]; mv = self.D = rd(ea)
        elif hi == 1:
            R[n] = (R[n] + 1) & 0xFFFF
        elif hi == 2:
            R[n] = (R[n] - 1) & 0xFFFF
        elif hi == 3:                                    # short branches
            a = R[self.P]
            off = rd(a)
            operand = (off,)
            k = n & 7
            if n == 0 or n == 8:
                cond = True
            elif k == 1:
                cond = self.Q == 1
            elif k == 2:
                cond = self.D == 0
            elif k == 3:
                cond = self.DF == 1
            else:
                cond = self._ef(k - 4) == 1
            if n >= 8:
                cond = not cond if n != 8 else False
            if cond:
                R[self.P] = (a & 0xFF00) | off
            else:
                R[self.P] = (a + 1) & 0xFFFF
        elif hi == 4:                                    # LDA
            ea = R[n]; mv = self.D = rd(ea)
            R[n] = (ea + 1) & 0xFFFF
        elif hi == 5:                                    # STR
            ea = R[n]; mv = self.D
            bus.wr(ea, mv)
        elif op == 0x60:                                 # IRX
            R[self.X] = (R[self.X] + 1) & 0xFFFF
        elif 0x61 <= op <= 0x67:                         # OUT
            ea = R[self.X]; mv = rd(ea)
            R[self.X] = (ea + 1) & 0xFFFF
            h = self.port_out.get(n)
            if h:
                h(mv)
        elif 0x69 <= op <= 0x6F:                         # INP
            h = self.port_in.get(n - 8)
            mv = (h() if h else 0xFF) & 0xFF
            ea = R[self.X]
            bus.wr(ea, mv); self.D = mv
        elif op == 0x70 or op == 0x71:                   # RET / DIS
            ea = R[self.X]
            b = rd(ea)
            R[self.X] = (ea + 1) & 0xFFFF
            self.X, self.P = b >> 4, b & 15
            self.IE = 1 if op == 0x70 else 0
        elif op == 0x72:                                 # LDXA
            ea = R[self.X]; mv = self.D = rd(ea)
            R[self.X] = (ea + 1) & 0xFFFF
        elif op == 0x73:                                 # STXD
            ea = R[self.X]; mv = self.D
            bus.wr(ea, mv)
            R[self.X] = (ea - 1) & 0xFFFF
        elif op in (0x74, 0x7C):                         # ADC / ADCI
            m = self._src(op == 0x7C)
            r = self.D + m + self.DF
            self.DF = r >> 8; self.D = r & 0xFF
        elif op in (0x75, 0x7D):                         # SDB / SDBI: M - D - !DF
            m = self._src(op == 0x7D)
            r = m + ((~self.D) & 0xFF) + self.DF
            self.DF = r >> 8; self.D = r & 0xFF
        elif op in (0x77, 0x7F):                         # SMB / SMBI: D - M - !DF
            m = self._src(op == 0x7F)
            r = self.D + ((~m) & 0xFF) + self.DF
            self.DF = r >> 8; self.D = r & 0xFF
        elif op == 0x76:                                 # SHRC
            c = self.D & 1
            self.D = (self.D >> 1) | (self.DF << 7); self.DF = c
        elif op == 0x7E:                                 # SHLC
            c = self.D >> 7
            self.D = ((self.D << 1) & 0xFF) | self.DF; self.DF = c
        elif op == 0x78:                                 # SAV
            ea = R[self.X]; mv = self.T
            bus.wr(ea, mv)
        elif op == 0x79:                                 # MARK
            self.T = (self.X << 4) | self.P
            ea = R[2]; mv = self.T
            bus.wr(ea, mv)
            self.X = self.P
            R[2] = (R[2] - 1) & 0xFFFF
        elif op == 0x7A:
            self._setq(0)
        elif op == 0x7B:
            self._setq(1)
        elif hi == 8:
            self.D = R[n] & 0xFF
        elif hi == 9:
            self.D = R[n] >> 8
        elif hi == 0xA:
            R[n] = (R[n] & 0xFF00) | self.D
        elif hi == 0xB:
            R[n] = (R[n] & 0x00FF) | (self.D << 8)
        elif hi == 0xC:                                  # long branches and skips
            cyc = 3
            if n in (0, 1, 2, 3, 9, 10, 11):
                a = R[self.P]
                h, l = rd(a), rd((a + 1) & 0xFFFF)
                operand = (h, l)
                cond = {0: True, 1: self.Q == 1, 2: self.D == 0, 3: self.DF == 1,
                        9: self.Q == 0, 10: self.D != 0, 11: self.DF == 0}[n]
                R[self.P] = ((h << 8) | l) if cond else (a + 2) & 0xFFFF
            elif n == 4:                                 # NOP
                pass
            else:                                        # long skips
                cond = {5: self.Q == 0, 6: self.D != 0, 7: self.DF == 0, 8: True,
                        12: self.IE == 1, 13: self.Q == 1, 14: self.D == 0,
                        15: self.DF == 1}[n]
                if cond:
                    R[self.P] = (R[self.P] + 2) & 0xFFFF
        elif hi == 0xD:
            self.P = n
        elif hi == 0xE:
            self.X = n
        elif hi == 0xF:
            if n == 6:                                   # SHR
                self.DF = self.D & 1; self.D >>= 1
            elif n == 14:                                # SHL
                self.DF = self.D >> 7; self.D = (self.D << 1) & 0xFF
            else:
                m = self._src(n >= 8)
                k = n & 7
                if k == 0: self.D = m
                elif k == 1: self.D |= m
                elif k == 2: self.D &= m
                elif k == 3: self.D ^= m
                elif k == 4:                             # ADD / ADI
                    r = self.D + m; self.DF = r >> 8; self.D = r & 0xFF
                elif k == 5:                             # SD / SDI: M - D
                    r = m + ((~self.D) & 0xFF) + 1; self.DF = r >> 8; self.D = r & 0xFF
                elif k == 7:                             # SM / SMI: D - M
                    r = self.D + ((~m) & 0xFF) + 1; self.DF = r >> 8; self.D = r & 0xFF
        else:
            raise RuntimeError('undefined opcode %02X at %04X' % (op, pc0))
        if self._ea is not None:                         # immediate or memory operand of F0-FF/7x
            if ea is None:
                ea = self._ea
            if mv is None:
                mv = self._mv
            if self._imm is not None:
                operand = (self._imm,)
            self._ea = self._mv = self._imm = None
        self.cycles += cyc
        self.insns += 1
        if self.trace_hook:
            self.trace_hook(TraceRecord(pc0, op, operand, ea, mv, cyc))
        return cyc

    _imm = None

    def _src(self, immediate):
        """Second operand of the ALU: the byte at R(P) (immediate) or M(R(X))."""
        R = self.R
        if immediate:
            a = R[self.P]
            m = self.bus.rd(a)
            R[self.P] = (a + 1) & 0xFFFF
            self._ea, self._mv, self._imm = a, m, m
        else:
            a = R[self.X]
            m = self.bus.rd(a)
            self._ea, self._mv, self._imm = a, m, None
        return m
