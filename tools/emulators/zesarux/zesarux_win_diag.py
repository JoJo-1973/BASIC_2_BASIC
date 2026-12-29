"""Diagnosis for the `run N` timeout seen with the Windows exe (13.1 Beta 1). Usage: python zesarux_win_diag.py [zesarux.exe]
Times `run 1000 / 10000 / 100000 / 1000000` in cpu-step mode and prints the prompt text after each; writes zesarux_diag.txt."""
import sys
sys.dont_write_bytecode = True
import os, time
if len(sys.argv) > 1:
    os.environ['ZESARUX_BIN'] = os.path.abspath(sys.argv[1])
os.environ.setdefault('ZRCP_TIMEOUT', '60')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zrcp import *
OUT = []
def say(*a):
    s = ' '.join(str(x) for x in a); OUT.append(s); print(s, flush=True)
try:
    for vo in ('null', None):
        z = Z(['--zx8081mem', '1'], vo=vo); say('video', vo or 'default window', '| version', z.cmd('get-version').strip())
        say('enter-cpu-step ->', repr(z.cmd('enter-cpu-step')[:80]))
        for n in (1000, 10000, 100000, 1000000):
            t = time.time()
            try:
                r = z.cmd('run %d' % n); say('run', n, 'took %.1f s' % (time.time() - t), '|', repr(r[-70:]))
            except Exception as e:
                say('run', n, 'FAILED after %.1f s:' % (time.time() - t), e); break
        say('registers:', z.cmd('get-registers')[:60] if True else '')
        z.close()
except Exception as e:
    say('ERROR', e)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'zesarux_diag.txt'), 'w').write('\n'.join(OUT) + '\n')
