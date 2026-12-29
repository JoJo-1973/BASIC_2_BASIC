"""MAME ZX80: (A) a few BASIC programs typed with the right keys (PRINT = key O in K mode), screen text and program bytes;
(B) every key_code row (105) pressed from the cleared screen (L-mode rows after the PRINT key): first byte of the edit line vs key_code.code.
Writes mame_cases.txt. INFERRED. Usage: python -B mame_zx80_cases.py [A|B]"""
import sys
sys.dont_write_bytecode = True
import os, atexit, traceback
HERE = os.path.dirname(os.path.abspath(__file__)); L = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); L.append(s)
atexit.register(lambda: open(os.path.join(HERE, 'mame_cases.txt'), 'w').write('\n'.join(L) + '\n'))
import mame_zx80 as m

FR = 700
def go(keys, ram='1K'):
    ks, _ = m.typing(keys, start=250)
    r = m.run(FR, keys=ks, dumps=[FR], ram=ram, ranges=[(0x4000, 0x100)])
    return r.get(FR)

def sysvar(e, a):
    b = e['mem'][0x4000]; return b[a - 0x4000] + 256 * b[a - 0x4000 + 1]

def edit_line(e):
    el = sysvar(e, 0x400A) - 0x4000; b = e['mem'][0x4000]
    out = bytearray()
    while el < len(b) and b[el] != 0x76: out.append(b[el]); el += 1
    return bytes(out)

def part_a():
    for name, keys in (('PRINT 1', ['O', '1', 'NEWLINE']), ('10 PRINT 1', ['1', '0', 'O', '1', 'NEWLINE']),
                       ('PRINT 1+2', ['O', '1', 'SHIFT+K', '2', 'NEWLINE'])):
        try:
            e = go(keys)
            pr = sysvar(e, 0x4028 - 0)  # placeholder, program bytes printed raw below
            say('A', name, 'screen', [l for l in m.screen_text(e['dfile']) if l], 'dfile', e['dfile'].hex(), 'sysvars+prog', e['mem'][0x4000][0x00:0x40].hex())
        except Exception:
            say('ERROR', name, traceback.format_exc())

def part_b():
    c = m._db()
    rows = c.execute("select key, modifier, plane_state, code from key_code where machine_id=1 and code is not null order by hw_y, hw_x").fetchall()
    bad = 0
    for key, mod, plane, code in rows:
        try:
            if mod == 'SHIFT': keys = ['SHIFT+' + key]
            elif plane == 'L_MODE': keys = ['O', key]
            else: keys = [key]
            e = go(keys)
            el = edit_line(e)
            got = el[-2] if plane == 'L_MODE' and len(el) >= 3 else (el[0] if el else None)  # last typed char: byte before the cursor
            if plane == 'L_MODE' and len(el) >= 2: got = el[-2]
            if mod == 'SHIFT' or plane != 'L_MODE':
                got = el[-2] if len(el) >= 2 else None
            ok = got == code; bad += not ok
            say('B', key, mod or '', plane or '', 'expected', code, 'got', got, 'OK' if ok else 'DIFF', 'edit', el.hex())
        except Exception:
            say('ERROR', key, traceback.format_exc())
    say('B total', len(rows), 'diff', bad)

def part_c():
    D = lambda n: list(str(n))
    cases = [('118 REM A', ['1', '1', '8', 'Y', 'A', 'NEWLINE']),
             ('10000 PRINT 1', D(10000) + ['O', '1', 'NEWLINE']),
             ('PRINT "A"="A"', ['O', 'SHIFT+Y', 'A', 'SHIFT+Y', 'SHIFT+L', 'SHIFT+Y', 'A', 'SHIFT+Y', 'NEWLINE']),
             ('PRINT "A"<"B"', ['O', 'SHIFT+Y', 'A', 'SHIFT+Y', 'SHIFT+N', 'SHIFT+Y', 'B', 'SHIFT+Y', 'NEWLINE']),
             ('PRINT "B">"A"', ['O', 'SHIFT+Y', 'B', 'SHIFT+Y', 'SHIFT+M', 'SHIFT+Y', 'A', 'SHIFT+Y', 'NEWLINE'])]
    for n in range(112, 120):
        cases.append(('PRINT CHR$(%d)' % n, ['O', 'C', 'H', 'R', 'SHIFT+U', 'SHIFT+I'] + D(n) + ['SHIFT+O', 'NEWLINE']))
    for name, keys in cases:
        try:
            e = go(keys)
            say('C', name, 'screen', [l for l in m.screen_text(e['dfile']) if l], 'dfile', e['dfile'].hex(), 'mem4000', e['mem'][0x4000][:0x60].hex())
        except Exception:
            say('ERROR', name, traceback.format_exc())

part = sys.argv[1] if len(sys.argv) > 1 else 'ABC'
if 'A' in part: part_a()
if 'B' in part: part_b()
if 'C' in part: part_c()
