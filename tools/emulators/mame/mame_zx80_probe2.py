"""Third MAME run: what the screen really shows for P / P 1 / P 1 NEWLINE: snapshot PNG + system variables. Writes mame_probe2.txt and PNGs in mame_snap/."""
import sys
sys.dont_write_bytecode = True
import os, atexit, shutil, glob, traceback
HERE = os.path.dirname(os.path.abspath(__file__)); L = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); L.append(s)
atexit.register(lambda: open(os.path.join(HERE, 'mame_probe2.txt'), 'w').write('\n'.join(L) + '\n'))
import mame_zx80 as m
out = os.path.join(HERE, 'mame_snap'); os.makedirs(out, exist_ok=True)
for name, keys in (('boot', []), ('P', ['P']), ('P1', ['P', '1']), ('P1N', ['P', '1', 'NEWLINE']), ('10P1N', ['1', '0', 'P', '1', 'NEWLINE'])):
    try:
        ks, _ = m.typing(keys, start=250)
        r = m.run(1500, keys=ks, dumps=[1500], ranges=[(0x4000, 0x60)], snap=True)
        e = r.get(1500)
        say(name, 'rc', r['_rc'], 'regs', {k: '%X' % v for k, v in e['regs'].items() if k in ('PC', 'SP')} if e else None)
        if e:
            say('  sysvars 4000:', e['mem'][0x4000].hex()); say('  dfile:', e['dfile'].hex())
        for f in glob.glob(os.path.join(r['_dir'], 'snap', '**', '*.png'), recursive=True):
            shutil.copy(f, os.path.join(out, name + '.png')); say('  png', name + '.png')
    except Exception:
        say('ERROR', name, traceback.format_exc())
