#!/usr/bin/env python3
"""Call the run-time functions of the Dartmouth BASIC object (GE-235) on the emulator.
Convention (BA-3 lines 740-966): argument in AX, result in AX, return through index word 1 (bru 1,1).
power: exponent in AX, base in QX.   Errors: spb rmess,1 with the message number in A (stop there, record, resume)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'gecos'))   # dis235, ge235_table stay with the disassembler
import emu235 as E
import numfmt as N


class Env:
    def __init__(self):
        self.m, self.sym = N.new()
        self.msgs = []

    def reset_out(self):
        s = self.sym
        for k in ('exon', 'yind', 'yodd'):
            self.m.wr(s[k], 0)

    def val(self):
        return E.ax2f(self.m.AX >> 20, self.m.AX & E.M20)

    def call(self, name, x=None, base=None, entry=None):
        m, s = self.m, self.sym
        m.ovfa = m.unfa = m.ovh = m.unh = m.dck = False
        m.AX = (E.f2ax(x)[0] << 20 | E.f2ax(x)[1]) if x is not None else m.AX
        m.QX = (E.f2ax(base)[0] << 20 | E.f2ax(base)[1]) if base is not None else 0
        m.group = 0
        m.wr(1, N.RET - 1); m.wr(2, 0); m.wr(3, 0)
        start = s[entry or name]
        stops = {N.RET, s['rmess']}
        m.steps = 0
        self.msgs = []
        pc = start
        while True:
            try:
                m.run(pc, stops=stops, maxsteps=400000)
            except E.Stop as st:
                p = st.args[0]
                if p == N.RET:
                    break
                # rmess: record and return to the caller (continue flag in Q: nonzero = go on)
                self.msgs.append((m.A, m.Q))
                pc = (m.xr(1) + 1) & 0o77777
                continue
        return self.val(), self.msgs

    def flags(self):
        m = self.m
        return dict(ov=m.ovfa, un=m.unfa, ovh=m.ovh, unh=m.unh, dck=m.dck)


def msgtext(env, n):
    """message number n -> 20-character field of the block 0o27521-0o30104 (BA-3 run-time messages, table 'mess')"""
    return None


if __name__ == '__main__':
    env = Env()
    import math
    tests = [('sqr', 4.0), ('sqr', 2.0), ('sqr', -4.0), ('sqr', 0.0), ('int', 7.8), ('int', -7.8), ('int', 0.5), ('int', -0.5),
             ('abs', -3.5), ('exp', 1.0), ('exp', 0.0), ('exp', -1.0), ('exp', 10.0), ('exp', 100.0), ('exp', 1000.0), ('exp', -1000.0),
             ('log', 1.0), ('log', 10.0), ('log', 0.0), ('log', -2.0), ('sin', 0.5), ('sin', 1.0), ('cos', 0.0), ('cos', 1.0),
             ('tan', 0.785398), ('atanf', 1.0), ('atanf', 100.0), ('atanf', -1.0)]
    for n, x in tests:
        try:
            v, msgs = env.call(n, x)
            print('%-6s %-10r -> %-22r msgs=%s %s' % (n, x, v, msgs, env.flags()))
        except Exception as e:
            print('%-6s %-10r ERR %s' % (n, x, e))
