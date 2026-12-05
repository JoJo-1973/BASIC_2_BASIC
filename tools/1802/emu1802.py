#!/usr/bin/env python3
"""Minimal RCA CDP1802 emulator (documented instruction set only).

Written for the BASIC 2 BASIC project to run 1802 ROMs (COMX-35 first).
It is a CPU + flat memory model, not a machine emulator: video, keyboard and
cassette are stubs. Results obtained with it are INFERRED, never TESTED.

Usage:
  emu1802.py ROM [--rom-base 0] [--ram START-END ...] [--steps N]
             [--break ADDR] [--dump START-END] [--ef1 toggle|0|1] [--trace N]
Library use: from emu1802 import CPU
"""
import argparse, sys


class CPU:
    def __init__(self, rom=b'', rom_base=0, rom_size=None):
        self.mem = bytearray(65536)
        self.writable = bytearray(65536)  # 1 = RAM
        self.R = [0] * 16
        self.D = 0
        self.DF = 0
        self.P = 0
        self.X = 0
        self.T = 0
        self.Q = 0
        self.IE = 1
        self.halted = False
        self.steps = 0
        self.ef = [0, 0, 0, 0]          # EF1..EF4 levels (callable overrides)
        self.ef_fn = [None] * 4
        self.out_hook = {}              # port -> fn(value)
        self.in_hook = {}               # port -> fn() -> value
        self.out_log = []
        self.write_hook = None          # fn(addr, value) for RAM writes
        if rom:
            self.mem[rom_base:rom_base + len(rom)] = rom

    def add_ram(self, start, end):
        for a in range(start, end + 1):
            self.writable[a] = 1

    # --- memory ---
    def rd(self, a):
        return self.mem[a & 0xFFFF]

    def wr(self, a, v):
        a &= 0xFFFF
        if self.writable[a]:
            self.mem[a] = v & 0xFF
            if self.write_hook:
                self.write_hook(a, v & 0xFF)

    @property
    def pc(self):
        return self.R[self.P]

    def fetch(self):
        v = self.mem[self.R[self.P]]
        self.R[self.P] = (self.R[self.P] + 1) & 0xFFFF
        return v

    def ef_level(self, n):
        f = self.ef_fn[n]
        return f(self) & 1 if f else self.ef[n] & 1

    def _alu(self, a, b, cin, sub=False):
        """a + b + cin (add) ; sets DF (carry / no-borrow)."""
        r = a + b + cin
        self.DF = 1 if r > 0xFF else 0
        return r & 0xFF

    def step(self):
        if self.halted:
            return False
        self.steps += 1
        op = self.fetch()
        hi, n = op >> 4, op & 15
        R = self.R
        M = self.rd
        if op == 0x00:                       # IDL
            self.halted = True
        elif hi == 0:                        # LDN
            self.D = M(R[n])
        elif hi == 1:
            R[n] = (R[n] + 1) & 0xFFFF
        elif hi == 2:
            R[n] = (R[n] - 1) & 0xFFFF
        elif hi == 3:                        # short branches
            off = self.fetch()
            cond = {0: True, 1: self.Q == 1, 2: self.D == 0, 3: self.DF == 1,
                    4: self.ef_level(0) == 1, 5: self.ef_level(1) == 1,
                    6: self.ef_level(2) == 1, 7: self.ef_level(3) == 1,
                    8: False, 9: self.Q == 0, 10: self.D != 0, 11: self.DF == 0,
                    12: self.ef_level(0) == 0, 13: self.ef_level(1) == 0,
                    14: self.ef_level(2) == 0, 15: self.ef_level(3) == 0}[n]
            if cond:
                R[self.P] = (R[self.P] & 0xFF00) | off
        elif hi == 4:
            self.D = M(R[n]); R[n] = (R[n] + 1) & 0xFFFF
        elif hi == 5:
            self.wr(R[n], self.D)
        elif op == 0x60:
            R[self.X] = (R[self.X] + 1) & 0xFFFF
        elif 0x61 <= op <= 0x67:
            v = M(R[self.X]); R[self.X] = (R[self.X] + 1) & 0xFFFF
            port = n
            self.out_log.append((self.steps, port, v))
            h = self.out_hook.get(port)
            if h: h(v)
        elif 0x69 <= op <= 0x6F:
            port = n - 8
            h = self.in_hook.get(port)
            v = h() if h else 0xFF
            self.wr(R[self.X], v); self.D = v
        elif op == 0x70 or op == 0x71:       # RET / DIS
            b = M(R[self.X]); R[self.X] = (R[self.X] + 1) & 0xFFFF
            self.X, self.P = b >> 4, b & 15
            self.IE = 1 if op == 0x70 else 0
        elif op == 0x72:                     # LDXA
            self.D = M(R[self.X]); R[self.X] = (R[self.X] + 1) & 0xFFFF
        elif op == 0x73:                     # STXD
            self.wr(R[self.X], self.D); R[self.X] = (R[self.X] - 1) & 0xFFFF
        elif op in (0x74, 0x7C):             # ADC / ADCI
            m = M(R[self.X]) if op == 0x74 else self.fetch()
            self.D = self._alu(self.D, m, self.DF)
        elif op in (0x75, 0x7D):             # SDB / SDBI : M - D - ~DF
            m = M(R[self.X]) if op == 0x75 else self.fetch()
            self.D = self._alu(m, (~self.D) & 0xFF, self.DF)
        elif op in (0x77, 0x7F):             # SMB / SMBI : D - M - ~DF
            m = M(R[self.X]) if op == 0x77 else self.fetch()
            self.D = self._alu(self.D, (~m) & 0xFF, self.DF)
        elif op == 0x76:                     # SHRC
            c = self.D & 1; self.D = (self.D >> 1) | (self.DF << 7); self.DF = c
        elif op == 0x7E:                     # SHLC
            c = self.D >> 7; self.D = ((self.D << 1) & 0xFF) | self.DF; self.DF = c
        elif op == 0x78:                     # SAV
            self.wr(R[self.X], self.T)
        elif op == 0x79:                     # MARK
            self.T = (self.X << 4) | self.P
            self.wr(R[2], self.T)
            self.X = self.P
            R[2] = (R[2] - 1) & 0xFFFF
        elif op == 0x7A:
            self.Q = 0
        elif op == 0x7B:
            self.Q = 1
        elif hi == 8:
            self.D = R[n] & 0xFF
        elif hi == 9:
            self.D = R[n] >> 8
        elif hi == 0xA:
            R[n] = (R[n] & 0xFF00) | self.D
        elif hi == 0xB:
            R[n] = (R[n] & 0x00FF) | (self.D << 8)
        elif hi == 0xC:                      # long branch / skip
            if n in (0, 1, 2, 3, 9, 10, 11):  # LBR LBQ LBZ LBDF LBNQ LBNZ LBNF
                h, l = self.fetch(), self.fetch()
                cond = {0: True, 1: self.Q == 1, 2: self.D == 0, 3: self.DF == 1,
                        9: self.Q == 0, 10: self.D != 0, 11: self.DF == 0}[n]
                if cond:
                    R[self.P] = (h << 8) | l
            elif n == 4:
                pass
            else:                            # long skips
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
            imm = n >= 8 and n != 6 and n != 14
            if n in (6, 14):                 # SHR / SHL
                if n == 6:
                    self.DF = self.D & 1; self.D >>= 1
                else:
                    self.DF = self.D >> 7; self.D = (self.D << 1) & 0xFF
            else:
                m = self.fetch() if n >= 8 else M(R[self.X])
                k = n & 7
                if k == 0: self.D = m
                elif k == 1: self.D |= m
                elif k == 2: self.D &= m
                elif k == 3: self.D ^= m
                elif k == 4: self.D = self._alu(self.D, m, 0)
                elif k == 5: self.D = self._alu(m, (~self.D) & 0xFF, 1)   # SD: M-D
                elif k == 7: self.D = self._alu(self.D, (~m) & 0xFF, 1)   # SM: D-M
        else:
            raise RuntimeError('unimplemented opcode %02X at %04X' % (op, R[self.P] - 1))
        return True

    def irq(self):
        """INT request (CDP1802): if IE=1, save X,P in T, X=2, P=1, IE=0."""
        if self.IE:
            self.T = (self.X << 4) | self.P
            self.X = 2
            self.P = 1
            self.IE = 0
            return True
        return False

    def run(self, steps=1000000, breaks=(), pc_hook=None, irq_every=0):
        breaks = set(breaks)
        for _ in range(steps):
            if irq_every and self.steps % irq_every == 0:
                self.irq()
            if self.pc in breaks:
                return 'break'
            if pc_hook and pc_hook(self):
                return 'hook'
            if not self.step():
                return 'halt'
        return 'steps'


def parse_range(s):
    a, b = s.split('-')
    return int(a, 0), int(b, 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('rom')
    ap.add_argument('--rom-base', type=lambda x: int(x, 0), default=0)
    ap.add_argument('--ram', action='append', default=[])
    ap.add_argument('--steps', type=int, default=1000000)
    ap.add_argument('--break', dest='brk', action='append', default=[])
    ap.add_argument('--dump', action='append', default=[])
    ap.add_argument('--ef1', default='toggle')
    a = ap.parse_args()
    cpu = CPU(open(a.rom, 'rb').read(), a.rom_base)
    for r in a.ram:
        cpu.add_ram(*parse_range(r))
    if a.ef1 == 'toggle':
        cpu.ef_fn[0] = lambda c: c.steps // 3
    else:
        cpu.ef[0] = int(a.ef1)
    why = cpu.run(a.steps, [int(b, 0) for b in a.brk])
    print('stopped:', why, 'steps', cpu.steps, 'PC %04X' % cpu.pc, 'D %02X' % cpu.D)
    for d in a.dump:
        s, e = parse_range(d)
        for i in range(s, e + 1, 16):
            row = cpu.mem[i:min(i + 16, e + 1)]
            print('%04X ' % i + ' '.join('%02X' % x for x in row))


if __name__ == '__main__':
    main()
