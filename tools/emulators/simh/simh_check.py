"""Checks the five requirements of the Altair chat for SIMH AltairZ80 (message 2026-12-27-1600). Writes a table to stdout.
Usage: SIMH_BIN=/path/altairz80 python simh_check.py [workdir]   (about 20 s)"""
import sys
sys.dont_write_bytecode = True   # no __pycache__ in the project folder
import os, sys, hashlib, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from simh_run import run, examine, BASE, SIO_88

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
SRC = os.path.join(ROOT, 'data', 'sources', 'altair')
W = sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp(prefix='simhchk_')
os.makedirs(W, exist_ok=True)
res = []


def rec(n, verdict, ev):
    res.append((n, verdict, ev)); print(n, verdict, ev, flush=True)


# images
subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'mits_tap2bin.py'), os.path.join(SRC, '8K BASIC Ver 2-0.tap'),
                os.path.join(W, '8k20.bin')], check=True, stdout=subprocess.DEVNULL)
for n, f in (('b10_sio', 'BASIC Ver 1-0.tap'), ('b10_2sio', 'BASIC Ver 1-0 for 2SIO.tap')):
    d = open(os.path.join(SRC, f), 'rb').read()
    assert d[:27] == bytes(27) and d[27] == 0x6A
    open(os.path.join(W, n + '.bin'), 'wb').write(d[28:])
BOOT = [('MEMORY SIZE?', '\r'), ('STRING SPACE?', '\r'), ('SIN-COS-TAN-ATN?', 'Y\r')]

# 1 headless, exit code, timeout on hang
r = run(os.path.join(W, '8k20.bin'), BOOT + [('OK', '')], BASE + SIO_88, workdir=W + '/p1')
h = run(os.path.join(W, '8k20.bin'), [('NEVER-APPEARS', '')], BASE + SIO_88, timeout=5, workdir=W + '/p1h')
rec(1, 'OK' if r['rc'] == 0 and h['rc'] in (124, 137, -9) else 'NOT OK',
    'no GUI; normal run rc=%s; hang killed by timeout rc=%s' % (r['rc'], h['rc']))

# 2 console capture, state dumps, breakpoint
r = run(os.path.join(W, '8k20.bin'), BOOT + [('OK', '10 A=7\r'), ('A=7', 'RUN\r'), ('OK', '')], BASE + SIO_88,
        tail=['e 23c-24b', 'e PC', 'e A', 'e SP', 'e HL', 'break 4e3', 'c', 'e PC', 'exit'], workdir=W + '/p2')
ex = examine(r['out'], '')
ok = '59047 BYTES FREE' in r['log'] and ex.get('23E') == '7F' and 'Breakpoint, PC: 004E3' in r['out']
rec(2, 'OK' if ok else 'NOT OK', 'console in console.log (%d chars); `e` prints registers and memory (TXTTAB 023E=%s%s); `break` stops at 004E3' % (
    len(r['log']), ex.get('23F'), ex.get('23E')))

# 3 key injection: 200 lines in 8K 2.0, loss rate
L = BOOT + [('OK', 'PRINT %d+%d\r' % (i, i * 7)) for i in range(200)] + [('OK', '')]
r = run(os.path.join(W, '8k20.bin'), L, BASE + SIO_88, workdir=W + '/p3')
bad = sum(1 for i in range(200) if 'PRINT %d+%d\n %d \n' % (i, i * 7, i * 8) not in r['log'])
rec(3, 'OK' if bad == 0 else 'NOT OK', '200 lines `PRINT i+7i` with expect/send: %d lost or wrong' % bad)
C = BOOT + [('OK', 'PRINT 2+8_9\r'), ('OK', 'PRINT 99@'), ('@', 'PRINT 4+4\r'), ('OK', '10 PRINT "X";:GOTO 10\r'),
            ('GOTO 10', 'RUN\r'), ('XXXXXXXXXXXXXXXX', '\x03'), ('OK', 'PRINT 5\x0f\r'), ('OK', 'PRINT 6\x1b\r'),
            ('OK', 'PRINT 7\r'), ('OK', '')]
r = run(os.path.join(W, '8k20.bin'), C, BASE + SIO_88, workdir=W + '/p3c')
lg = r['log']
ctl = {'rubout _': 'PRINT 2+8_9\n 11 ' in lg, '@ kills line': 'PRINT 4+4\n 8 ' in lg, 'CTRL+C': 'BREAK IN 10' in lg,
       'CTRL+O hides output': 'PRINT 5\nOK' in lg, 'ESC ignored': 'PRINT 6\n 6 ' in lg}
rec('3b', 'OK' if all(ctl.values()) else 'PARTIAL', 'editor codes in 2.0: ' + ', '.join('%s=%s' % kv for kv in ctl.items()))

# 4 versions
for n, setup, name in (('b10_sio', BASE + SIO_88, '1.0 (88-SIO patched, md5 12961a9a...)'), ('b10_2sio', BASE, '1.0 for 88-2SIO (md5 1a2869d6...)')):
    r = run(os.path.join(W, n + '.bin'), [('MEMSIZ?', '\r'), ('WANT SIN-COS-ATN?', 'Y\r'), ('READY', 'PRINT 2+3\r'),
                                          ('READY', 'PRINT SIN(1)\r'), ('READY', '')], setup, workdir=W + '/p4' + n)
    ok = ' 5 ' in r['log'] and ' .841471 ' in r['log'] and '8080 BASIC VER 1.0' in r['log']
    rec('4 ' + name, 'OK' if ok else 'NOT OK', 'READY, PRINT 2+3 -> 5, PRINT SIN(1) -> .841471' if ok else r['log'][-200:])
rec('4 paper tape', 'PARTIAL', 'tape bytes can be fed to the SIO with `attach sio <file>`; the toggled-in bootstrap of the real machine is not in the sources, so only the flat binary (load) is run')

# 5 reproducibility
r1 = run(os.path.join(W, '8k20.bin'), L, BASE + SIO_88, workdir=W + '/p5a')
r2 = run(os.path.join(W, '8k20.bin'), L, BASE + SIO_88, workdir=W + '/p5b')
same = r1['log'] == r2['log']
rec(5, 'OK' if same else 'NOT OK', 'two runs of 200 lines: console logs identical (md5 %s); no throttle set, the run is paced by the script (expect), not by the host speed'
    % hashlib.md5(r1['log'].encode()).hexdigest())
