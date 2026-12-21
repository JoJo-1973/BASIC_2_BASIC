"""Instruction trace in the text format of the Emma 02 debugger (history window, SCRT mode on).

One line per instruction: `AAAA: MNEM operand effect`. With the SCRT convention of the machine
(call routine at 2E14, return routine at 31EB) a subroutine call is one line `CALL tttt` and a
return one line `RETURN`; the instructions of the two routines are not listed.
Lines are compared after collapsing the blanks, so trailing and padding blanks do not matter.
"""
NAMES = {
    0x00: 'IDL', 0x38: 'SKP', 0x60: 'IRX', 0x70: 'RET', 0x71: 'DIS', 0x72: 'LDXA', 0x73: 'STXD',
    0x74: 'ADC', 0x75: 'SDB', 0x76: 'SHRC', 0x77: 'SMB', 0x78: 'SAV', 0x79: 'MARK', 0x7A: 'REQ',
    0x7B: 'SEQ', 0x7C: 'ADCI', 0x7D: 'SDBI', 0x7E: 'SHLC', 0x7F: 'SMBI',
    0xC0: 'LBR', 0xC1: 'LBQ', 0xC2: 'LBZ', 0xC3: 'LBDF', 0xC4: 'NOP', 0xC5: 'LSNQ', 0xC6: 'LSNZ',
    0xC7: 'LSNF', 0xC8: 'NLBR', 0xC9: 'LBNQ', 0xCA: 'LBNZ', 0xCB: 'LBNF', 0xCC: 'LSIE', 0xCD: 'LSQ',
    0xCE: 'LSZ', 0xCF: 'LSDF',
    0xF0: 'LDX', 0xF1: 'OR', 0xF2: 'AND', 0xF3: 'XOR', 0xF4: 'ADD', 0xF5: 'SD', 0xF6: 'SHR',
    0xF7: 'SM', 0xF8: 'LDI', 0xF9: 'ORI', 0xFA: 'ANI', 0xFB: 'XRI', 0xFC: 'ADI', 0xFD: 'SDI',
    0xFE: 'SHL', 0xFF: 'SMI',
}
SHORT = ['BR', 'BQ', 'BZ', 'BDF', 'B1', 'B2', 'B3', 'B4', 'SKP', 'BNQ', 'BNZ', 'BNF', 'BN1', 'BN2', 'BN3', 'BN4']
HI = {0x0: 'LDN', 0x1: 'INC', 0x2: 'DEC', 0x4: 'LDA', 0x5: 'STR', 0x8: 'GLO', 0x9: 'GHI',
      0xA: 'PLO', 0xB: 'PHI', 0xD: 'SEP', 0xE: 'SEX'}
ARITH = {0x74, 0x75, 0x76, 0x77, 0x7C, 0x7D, 0x7E, 0x7F, 0xF4, 0xF5, 0xF6, 0xF7, 0xFC, 0xFD, 0xFE, 0xFF}
LOGIC = {0xF1, 0xF2, 0xF3, 0xF8, 0xF9, 0xFA, 0xFB}
IMM = {0x7C, 0x7D, 0x7F, 0xF8, 0xF9, 0xFA, 0xFB, 0xFC, 0xFD, 0xFF}


def fmt(rec, cpu):
    """Format one instruction record; registers are read after execution."""
    op, pc = rec.op, rec.pc
    hi, n = op >> 4, op & 15
    R = cpu.R
    if hi == 3:
        return '%04X: %s %02X' % (pc, SHORT[n], rec.operand[0])
    if hi == 0xC and rec.operand:
        return '%04X: %s %04X' % (pc, NAMES[op], (rec.operand[0] << 8) | rec.operand[1])
    if 0x61 <= op <= 0x67:
        return '%04X: OUT %d [%02X]' % (pc, n, rec.mv)
    if 0x69 <= op <= 0x6F:
        return '%04X: INP %d D=M(%04X)=%02X' % (pc, n - 8, rec.ea, rec.mv)
    if op == 0x60:
        return '%04X: IRX R%X=%04X' % (pc, cpu.X, R[cpu.X])
    if op in (0x70, 0x71):
        return '%04X: %s P=R%X, X=R%X' % (pc, NAMES[op], cpu.P, cpu.X)
    if op in (0x72,) or hi in (0, 4) and op != 0 or op == 0xF0:
        name = NAMES.get(op) or HI[hi]
        opnd = '' if op in (0x72, 0xF0) else ' R%X' % n
        return '%04X: %s%s D=M(%04X)=%02X' % (pc, name, opnd, rec.ea, rec.mv)
    if hi == 5 or op in (0x73, 0x78, 0x79):
        name = NAMES.get(op) or HI[hi]
        opnd = ' R%X' % n if hi == 5 else ''
        return '%04X: %s%s M(%04X)=%02X' % (pc, name, opnd, rec.ea, rec.mv)
    if hi in (1, 2, 0xA, 0xB):
        return '%04X: %s R%X R%X=%04X' % (pc, HI[hi], n, n, R[n])
    if hi in (8, 9):
        return '%04X: %s R%X D=%02X' % (pc, HI[hi], n, cpu.D)
    if hi in (0xD, 0xE):
        return '%04X: %s R%X' % (pc, HI[hi], n)
    if op in ARITH:
        opnd = ' %02X' % rec.operand[0] if op in IMM else ''
        return '%04X: %s%s D=%02X, DF=%d' % (pc, NAMES[op], opnd, cpu.D, cpu.DF)
    if op in LOGIC:
        opnd = ' %02X' % rec.operand[0] if op in IMM else ''
        return '%04X: %s%s D=%02X' % (pc, NAMES[op], opnd, cpu.D)
    return '%04X: %s' % (pc, NAMES.get(op, '?%02X' % op))


def norm(line):
    return ' '.join(line.split())


class Tracer:
    """Collects Emma-style lines while `enabled`; hides the instructions of the SCRT routines."""

    def __init__(self, machine, limit=None):
        self.m = machine
        self.cpu = machine.cpu
        scrt = machine.desc['scrt']
        self.call_reg, self.call_addr = scrt['call_reg'], int(scrt['call_addr'], 0)
        self.ret_reg, self.ret_addr = scrt['return_reg'], int(scrt['return_addr'], 0)
        self.lines = []
        self.enabled = False
        self.hide = False
        self._loop = None
        self.limit = limit
        self.cpu.trace_hook = self.hook

    def hook(self, rec):
        cpu = self.cpu
        if self.hide:
            if cpu.P == 3 or cpu.P == 1:
                self.hide = False
            return
        if not self.enabled:
            return
        op = rec.op
        if op == 0xD0 | self.call_reg and cpu.R[self.call_reg] == self.call_addr:
            a = (cpu.bus.rd(rec.pc + 1) << 8) | cpu.bus.rd(rec.pc + 2)
            self.lines.append('%04X: CALL %04X' % (rec.pc, a))
            self.hide = True
            return
        if op == 0xD0 | self.ret_reg and cpu.R[self.ret_reg] == self.ret_addr:
            self.lines.append('%04X: RETURN' % rec.pc)
            self.hide = True
            return
        # the debugger prints a run of identical taken self-branches (B4 F3 at F3 ...) once
        if 0x30 <= op <= 0x3F and cpu.pc == rec.pc:
            if self._loop == rec.pc:
                return
            self._loop = rec.pc
        else:
            self._loop = None
        self.lines.append(fmt(rec, cpu))
        if self.limit and len(self.lines) >= self.limit:
            self.enabled = False


def load_reference(path):
    out = []
    for l in open(path, encoding='latin-1').read().splitlines():
        if len(l) > 5 and l[4] == ':' and all(c in '0123456789ABCDEF' for c in l[:4]):
            out.append(norm(l))
    return out
