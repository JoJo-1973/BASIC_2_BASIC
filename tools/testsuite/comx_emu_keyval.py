"""Value of KEY for every raw key code of the COMX-35 keyboard, on the INTERNAL emulator (tools/emulators/harness/comx_api.py, owner Emulatori).
A program polls `10 K=KEY:IF K=0 THEN GOTO 10`, then prints K; one raw code is fed to the running program. INFERRED (internal emulator); Emma decides.

  python tools/testsuite/comx_emu_keyval.py [--board] [--config box] [--from 0x00] [--to 0x90]
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools", "emulators"))
from harness import comx_api as A          # noqa: E402


def main(a):
    def opt(n, d):
        return a[a.index(n) + 1] if n in a else d
    board = '--board' in a
    config = opt('--config', 'box')
    lo, hi = int(opt('--from', '0'), 0), int(opt('--to', '0x90'), 0)
    m0 = A.boot(board=board, config=config)
    for l in ('10 K=KEY:IF K=0 THEN GOTO 10', '20 PRINT K', 'RUN'):
        A.type_line(m0, l + '\n')
    m0.run_until(lambda mm: mm.frames > m0.frames + 20, 4_000_000)
    s = A.snapshot(m0)
    for c in range(lo, hi):
        m = A.restore(s)
        f = m.frames
        m.feed_timed([c], 1, f + 2)
        m.run_until(lambda mm: mm.frames > f + 40, 8_000_000)
        scr = A.screen80(m) if board else A.screen40(m)
        txt = scr[0] if isinstance(scr, tuple) else scr
        lines = [l.strip() for l in (txt if isinstance(txt, list) else str(txt).splitlines()) if l.strip()]
        print('%02X -> %s' % (c, ' | '.join(lines[-3:])))


if __name__ == '__main__':
    main(sys.argv[1:])
