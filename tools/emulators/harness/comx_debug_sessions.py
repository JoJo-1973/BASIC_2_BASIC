"""Debugger sessions of tests/comx35/debugger/ replayed on the internal emulator (INFERRED), without the user.
D01: a real error with the 80-column board on: where does the CPU go and where does it stop?
Usage: python harness/comx_debug_sessions.py d01"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from harness.comx_api import boot, type_line, screen80, printed_text


def d01():
    m = boot(board=True)
    for a, n in ((0x108B, 'OUT 1,01 (error routine)'), (0xC24A, 'board output routine')):
        m.add_break(a, n)
    m.feed([ord(c) for c in 'x'])           # placeholder, removed below
    m.key_queue.clear()
    from harness.comx_api import codes_for
    m.feed(codes_for('goto 999\n'))
    out = []
    for _ in range(12):
        h = m.run_to_hit(60)
        if not h:
            break
        out.append(h)
    return m, out


if __name__ == '__main__':
    if sys.argv[1:2] == ['d01']:
        m, hits = d01()
        for f, cyc, kind, addr, name, D, RF in hits:
            print('frame %d cycle %d %s %04X %s D=%02X RF=%04X' % (f, cyc, kind, addr, name, D, RF))
        print('slot after:', m.slot, 'halted:', m.cpu.halted, 'IE:', m.cpu.IE)
        print([r.rstrip() for r in screen80(m)[0] if r.strip()])
