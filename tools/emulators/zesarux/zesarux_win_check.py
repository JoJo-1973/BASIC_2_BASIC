"""Checks of ZEsarUX for the ZX80 on the user's machine (Windows exe or a Linux build). INFERRED.
Usage: python zesarux_win_check.py [path-to-zesarux.exe]      Writes zesarux_report.txt next to this file and prints it.
Tests: version and ROM md5; 1 KB / 16 KB; reproducibility of boots with several options; keys at matrix level;
screen reading (display file, get-ocr, save-screen) with the null video driver and with a normal window; exit code."""
import sys
sys.dont_write_bytecode = True   # no __pycache__ in the project folder
import hashlib, os, sys, time
if len(sys.argv) > 1:
    os.environ['ZESARUX_BIN'] = os.path.abspath(sys.argv[1])
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zx80_keys import *

OUT = []
import atexit
REPORT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'zesarux_report.txt')
atexit.register(lambda: open(REPORT, 'w').write('\n'.join(OUT) + '\n'))   # also after an error
def say(*a):
    s = ' '.join(str(x) for x in a); OUT.append(s); print(s, flush=True)

def new(mem='1', opts=(), vo='null', port=10000):
    z = Z(['--zx8081mem', mem, *opts], port=port, vo=vo)
    return z

def regs(z):
    return z.cmd('get-registers')[:60].strip()

say('ZEsarUX binary:', ZB)
z = new(); say('version:', z.cmd('get-version').strip(), '| machine:', z.cmd('get-current-machine').strip())
rom = bytes.fromhex(z.cmd('read-memory 0 4096').strip()); say('ROM md5:', hashlib.md5(rom).hexdigest(), '(expected e03bd725f98be45aac39c85f7fd41ce4)')
z.cmd('enter-cpu-step'); z.cmd('run 1000000'); say('1 KB after boot:', regs(z))
say('exit code:', z.close())
z = new('16'); z.cmd('enter-cpu-step'); z.cmd('run 1000000'); say('16 KB after boot:', regs(z)); z.close()

say('--- reproducibility: 3 boots of 1,000,000 opcodes per option set (identical lines = reproducible)')
for name, o in (('default', ()), ('no autoframeskip', ('--disable-autoframeskip',)), ('frameskip 0', ('--frameskip', '0')),
                ('realvideo', ('--realvideo',)), ('emulator speed 10000%', ('--emulatorspeed', '10000'))):
    rs = []
    for i in range(3):
        try:
            z = new('1', o); z.cmd('enter-cpu-step'); z.cmd('run 1000000'); rs.append(regs(z)[:30]); z.close()
        except Exception as e:
            rs.append('ERROR ' + str(e)[:40])
            try: z.p.kill()
            except Exception: pass
    say(name, '->', rs, '| REPRODUCIBLE' if len(set(rs)) == 1 and 'ERROR' not in rs[0] else '| not reproducible')

say('--- keys and screen')
for vo in ('null', None):
    z = new('1', (), vo=vo)
    z.cmd('enter-cpu-step'); z.cmd('run 1000000')
    for k in ([P], [D(2)], [S, K], [D(3)]): press(z, k)
    b = dfile(z); say('video', vo or 'default window', '| display file end:', b.rstrip(b'\x76')[-8:].hex())
    z.cmd('exit-cpu-step'); time.sleep(2)
    ocr = z.cmd('get-ocr'); say('  get-ocr non-blank characters:', sum(1 for c in ocr if c not in ' \n\r'))
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'screen_%s.bmp' % (vo or 'win'))
    r = z.cmd('save-screen ' + f); time.sleep(0.5)
    say('  save-screen:', 'file written, %d bytes' % os.path.getsize(f) if os.path.exists(f) else 'no file', '|', r.strip()[:60])
    z.close()
