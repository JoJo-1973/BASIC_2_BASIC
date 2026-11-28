"""Generic NMOS 6502 emulator for code analysis (no cycle timing, no interrupts).

Core: CPU(mem) with a 64 KB bytearray. Machine specifics are plugged in from outside:
  rom_ranges : list of (lo, hi) inclusive; writes there are ignored
  io_read    : dict {addr: f(cpu) -> byte}   (called instead of reading memory)
  io_write   : dict {addr: f(cpu, value)}    (called instead of writing memory)
  stop_at    : set of PCs; run() returns when PC reaches one (before executing it)
Running: cpu.run(max_steps) -> reason string ('stop:XXXX', 'brk', 'timeout').
Exceptions: IllegalOpcode on undocumented opcodes. BRK stops run() (returns 'brk')
unless cpu.brk_vector is True, in which case it vectors through $FFFE as a real 6502.
Decimal mode (ADC/SBC with D=1) is implemented NMOS-style.
Load images with cpu.load(mem_dict_or_bytes, addr=None).
"""
from asm6502 import OPS

DEC = {code: (mn, mode) for mn, d in OPS.items() for mode, code in d.items()}
LEN = {'imp':1,'acc':1,'imm':2,'zp':2,'zpx':2,'zpy':2,'rel':2,'indx':2,'indy':2,'abs':3,'absx':3,'absy':3,'ind':3}

class IllegalOpcode(Exception): pass

class CPU:
    def __init__(s, pc=None, rom_ranges=(), io_read=None, io_write=None, stop_at=()):
        s.m = bytearray(65536)
        s.a = s.x = s.y = 0; s.sp = 0xFF; s.p = 0x24
        s.rom = list(rom_ranges); s.io_read = io_read or {}; s.io_write = io_write or {}
        s.stop_at = set(stop_at); s.steps = 0; s.brk_vector = False
        s.pc = pc if pc is not None else 0
    def load(s, data, addr=None):
        if isinstance(data, dict):
            for a, v in data.items(): s.m[a] = v
        else:
            for i, v in enumerate(data): s.m[(addr + i) & 0xFFFF] = v
    def reset(s): s.pc = s.m[0xFFFC] | (s.m[0xFFFD] << 8); s.sp = 0xFF; s.p = 0x24
    def rd(s, a):
        a &= 0xFFFF
        f = s.io_read.get(a)
        return f(s) & 0xFF if f else s.m[a]
    def wr(s, a, v):
        a &= 0xFFFF; v &= 0xFF
        f = s.io_write.get(a)
        if f: f(s, v); return
        for lo, hi in s.rom:
            if lo <= a <= hi: return
        s.m[a] = v
    def w16(s, a): return s.m[a] | (s.m[(a + 1) & 0xFFFF] << 8)
    def flag(s, b): return (s.p >> b) & 1
    def setf(s, b, v): s.p = (s.p | (1 << b)) if v else (s.p & ~(1 << b))
    def nz(s, v): s.setf(1, v == 0); s.setf(7, v & 0x80); return v
    def push(s, v): s.m[0x100 + s.sp] = v & 0xFF; s.sp = (s.sp - 1) & 0xFF
    def pop(s): s.sp = (s.sp + 1) & 0xFF; return s.m[0x100 + s.sp]
    def step(s):
        s.steps += 1
        pc = s.pc; op = s.m[pc]
        if op not in DEC: raise IllegalOpcode(f'opcode {op:02X} at {pc:04X}')
        mn, mode = DEC[op]
        b1 = s.m[(pc + 1) & 0xFFFF]; w = b1 | (s.m[(pc + 2) & 0xFFFF] << 8)
        s.pc = (pc + LEN[mode]) & 0xFFFF
        ad = None
        if mode == 'zp': ad = b1
        elif mode == 'zpx': ad = (b1 + s.x) & 0xFF
        elif mode == 'zpy': ad = (b1 + s.y) & 0xFF
        elif mode == 'abs': ad = w
        elif mode == 'absx': ad = (w + s.x) & 0xFFFF
        elif mode == 'absy': ad = (w + s.y) & 0xFFFF
        elif mode == 'indx': z = (b1 + s.x) & 0xFF; ad = s.m[z] | (s.m[(z + 1) & 0xFF] << 8)
        elif mode == 'indy': ad = ((s.m[b1] | (s.m[(b1 + 1) & 0xFF] << 8)) + s.y) & 0xFFFF
        elif mode == 'ind': ad = s.m[w] | (s.m[(w & 0xFF00) | ((w + 1) & 0xFF)] << 8)   # JMP ($xxFF) page bug
        def get():
            if mode == 'imm': return b1
            if mode == 'acc': return s.a
            return s.rd(ad)
        def put(v):
            if mode == 'acc': s.a = v & 0xFF
            else: s.wr(ad, v)
        C = s.flag(0)
        if mn == 'LDA': s.a = s.nz(get())
        elif mn == 'LDX': s.x = s.nz(get())
        elif mn == 'LDY': s.y = s.nz(get())
        elif mn == 'STA': s.wr(ad, s.a)
        elif mn == 'STX': s.wr(ad, s.x)
        elif mn == 'STY': s.wr(ad, s.y)
        elif mn == 'ADC':
            v = get()
            if s.flag(3):
                lo = (s.a & 15) + (v & 15) + C
                if lo > 9: lo += 6
                hi = (s.a >> 4) + (v >> 4) + (lo > 15)
                r = s.a + v + C
                s.setf(1, (r & 0xFF) == 0); s.setf(7, (hi << 4) & 0x80)
                s.setf(6, (~(s.a ^ v)) & (s.a ^ (hi << 4)) & 0x80)
                if hi > 9: hi += 6
                s.setf(0, hi > 15); s.a = ((hi << 4) | (lo & 15)) & 0xFF
            else:
                r = s.a + v + C
                s.setf(6, (~(s.a ^ v)) & (s.a ^ r) & 0x80); s.setf(0, r > 0xFF); s.a = s.nz(r & 0xFF)
        elif mn == 'SBC':
            v = get(); r = s.a - v - (1 - C)
            s.setf(6, (s.a ^ v) & (s.a ^ r) & 0x80)
            if s.flag(3):
                lo = (s.a & 15) - (v & 15) - (1 - C)
                hi = (s.a >> 4) - (v >> 4)
                if lo < 0: lo -= 6; hi -= 1
                if hi < 0: hi -= 6
                s.setf(0, r >= 0); s.nz(r & 0xFF)
                s.a = ((hi << 4) | (lo & 15)) & 0xFF
            else:
                s.setf(0, r >= 0); s.a = s.nz(r & 0xFF)
        elif mn in ('AND', 'ORA', 'EOR'):
            v = get(); s.a = s.nz(s.a & v if mn == 'AND' else s.a | v if mn == 'ORA' else s.a ^ v)
        elif mn in ('CMP', 'CPX', 'CPY'):
            r = {'CMP': s.a, 'CPX': s.x, 'CPY': s.y}[mn]; v = get(); s.setf(0, r >= v); s.nz((r - v) & 0xFF)
        elif mn == 'BIT':
            v = get(); s.setf(1, (s.a & v) == 0); s.setf(7, v & 0x80); s.setf(6, v & 0x40)
        elif mn in ('ASL', 'LSR', 'ROL', 'ROR'):
            v = get()
            if mn == 'ASL': c = v >> 7; r = (v << 1) & 0xFF
            elif mn == 'LSR': c = v & 1; r = v >> 1
            elif mn == 'ROL': c = v >> 7; r = ((v << 1) | C) & 0xFF
            else: c = v & 1; r = (v >> 1) | (C << 7)
            s.setf(0, c); put(s.nz(r))
        elif mn in ('INC', 'DEC'): put(s.nz((get() + (1 if mn == 'INC' else -1)) & 0xFF))
        elif mn == 'INX': s.x = s.nz((s.x + 1) & 0xFF)
        elif mn == 'DEX': s.x = s.nz((s.x - 1) & 0xFF)
        elif mn == 'INY': s.y = s.nz((s.y + 1) & 0xFF)
        elif mn == 'DEY': s.y = s.nz((s.y - 1) & 0xFF)
        elif mn == 'TAX': s.x = s.nz(s.a)
        elif mn == 'TAY': s.y = s.nz(s.a)
        elif mn == 'TXA': s.a = s.nz(s.x)
        elif mn == 'TYA': s.a = s.nz(s.y)
        elif mn == 'TSX': s.x = s.nz(s.sp)
        elif mn == 'TXS': s.sp = s.x
        elif mn == 'PHA': s.push(s.a)
        elif mn == 'PLA': s.a = s.nz(s.pop())
        elif mn == 'PHP': s.push(s.p | 0x30)
        elif mn == 'PLP': s.p = (s.pop() | 0x20) & ~0x10
        elif mn == 'JMP': s.pc = ad
        elif mn == 'JSR': r = (s.pc - 1) & 0xFFFF; s.push(r >> 8); s.push(r); s.pc = w
        elif mn == 'RTS': lo = s.pop(); hi = s.pop(); s.pc = (((hi << 8) | lo) + 1) & 0xFFFF
        elif mn == 'RTI': s.p = (s.pop() | 0x20) & ~0x10; lo = s.pop(); hi = s.pop(); s.pc = (hi << 8) | lo
        elif mode == 'rel':
            cond = {'BPL': not s.flag(7), 'BMI': s.flag(7), 'BVC': not s.flag(6), 'BVS': s.flag(6),
                    'BCC': not C, 'BCS': C, 'BNE': not s.flag(1), 'BEQ': s.flag(1)}[mn]
            if cond: s.pc = (s.pc + (b1 - 256 if b1 & 0x80 else b1)) & 0xFFFF
        elif mn == 'CLC': s.setf(0, 0)
        elif mn == 'SEC': s.setf(0, 1)
        elif mn == 'CLD': s.setf(3, 0)
        elif mn == 'SED': s.setf(3, 1)
        elif mn == 'CLI': s.setf(2, 0)
        elif mn == 'SEI': s.setf(2, 1)
        elif mn == 'CLV': s.setf(6, 0)
        elif mn == 'NOP': pass
        elif mn == 'BRK':
            if not s.brk_vector: s.pc = pc; return 'brk'
            r = (s.pc + 1) & 0xFFFF; s.push(r >> 8); s.push(r); s.push(s.p | 0x30); s.setf(2, 1); s.pc = s.w16(0xFFFE)
        else: raise IllegalOpcode(mn)
    def run(s, max_steps=20_000_000):
        """Run until a stop_at address is reached, BRK (if not vectored) or max_steps."""
        while s.steps < max_steps:
            if s.pc in s.stop_at: return f'stop:{s.pc:04X}'
            if s.step() == 'brk': return 'brk'
        return 'timeout'
    def disasm(s, a, n=1):
        out = []
        for _ in range(n):
            mn, mode = DEC.get(s.m[a], ('???', 'imp')); L = LEN[mode]
            out.append(f'{a:04X}  {" ".join(f"{s.m[(a+i)&0xFFFF]:02X}" for i in range(L)):<9} {mn} {mode}'); a += L
        return '\n'.join(out)
