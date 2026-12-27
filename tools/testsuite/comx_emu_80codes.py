"""Effect of PRINT CHR$(n) codes on the 80-column board, on the INTERNAL emulator (owner of the emulator: Emulatori). INFERRED; Emma decides.
  python tools/testsuite/comx_emu_80codes.py 132,133,135
Per code: boot with board, CARD S4, print row marker, PRINT "AB";CHR$(n);"CD", dump the first non-empty screen80 rows."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools", "emulators"))
from harness import comx_api as A  # noqa: E402

def main(a):
    codes = [int(x, 0) for x in a[0].split(',')]
    m0 = A.boot(board=True, config='box')
    A.type_line(m0, 'CARD S4\n')
    A.type_line(m0, 'PRINT CHR$(8)\n')
    s = A.snapshot(m0)
    for c in codes:
        m = A.restore(s)
        A.type_line(m, 'PRINT "AB";CHR$(%d);"CD"\n' % c)
        m.run_until(lambda mm, f=m.frames: mm.frames > f + 150, 20_000_000)
        scr = A.screen80(m)
        rows = scr[0] if isinstance(scr, tuple) else scr
        rows = rows if isinstance(rows, list) else str(rows).splitlines()
        print('%3d -> %s' % (c, ' | '.join(r.rstrip() for r in rows if r.strip())))
main(sys.argv[1:])
