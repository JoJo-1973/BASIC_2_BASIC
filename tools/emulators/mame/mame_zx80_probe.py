"""Second MAME run: key timing variants and a few BASIC lines; writes mame_probe.txt. Usage: python -B mame_zx80_probe.py"""
import sys
sys.dont_write_bytecode = True
import os, atexit, traceback
HERE = os.path.dirname(os.path.abspath(__file__)); L = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); L.append(s)
atexit.register(lambda: open(os.path.join(HERE, 'mame_probe.txt'), 'w').write('\n'.join(L) + '\n'))
import mame_zx80 as m

def go(keys, hold, gap, frames=1500, ram='1K'):
    ks, nxt = m.typing(keys, start=250, hold=hold, gap=gap)
    e = m.run(frames, keys=ks, dumps=[frames], ram=ram).get(frames)
    if not e: return 'NO DUMP', None
    txt = [l for l in m.screen_text(e['dfile']) if l]
    return txt, e['dfile'].hex()

for keys in (['P'], ['P', '1'], ['P', '1', 'NEWLINE'], ['1', '0', 'P', '1', 'NEWLINE'], ['P', '2', 'NEWLINE'], ['P', 'SPACE', '1', 'NEWLINE']):
    for hold, gap in ((6, 6), (12, 12), (3, 10)):
        try:
            t, raw = go(keys, hold, gap)
            say(keys, 'hold', hold, 'gap', gap, '->', t, raw)
        except Exception:
            say('ERROR', keys, traceback.format_exc())
