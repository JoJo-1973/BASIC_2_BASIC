"""First run of MAME zx80 on Windows: writes mame_report.txt next to this file. Usage: python -B mame_zx80_check.py"""
import sys
sys.dont_write_bytecode = True
import os, subprocess, atexit, traceback
HERE = os.path.dirname(os.path.abspath(__file__))
REPORT = os.path.join(HERE, 'mame_report.txt')
L = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); L.append(s)
atexit.register(lambda: open(REPORT, 'w').write('\n'.join(L) + '\n'))
import mame_zx80 as m

def step(name, f):
    try:
        say('==', name); f()
    except Exception:
        say('ERROR', traceback.format_exc())

def verify():
    p = subprocess.run([m.MAME, 'zx80', '-rompath', m.ROMS, '-verifyroms'], cwd=m.MAMEDIR, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120)
    say(p.stdout.decode(errors='replace').strip(), 'rc', p.returncode)

def boot():
    r = m.run(300, dumps=[100, 300], ranges=[(0x4000, 80)])
    say('rc', r['_rc'], r['_log'][-200:])
    for fr in (100, 300):
        e = r.get(fr)
        if not e: say('frame', fr, 'NO DUMP'); continue
        say('frame', fr, {k: '%X' % v for k, v in e['regs'].items() if k in ('PC', 'SP', 'I', 'R')}, 'screen', m.screen_text(e['dfile']))

def typed(keys, ram='1K', frames=900):
    ks, nxt = m.typing(keys, start=250)
    return m.run(frames, keys=ks, dumps=[frames], ram=ram, ranges=[(0x4000, 64)])

def repro():
    a = typed(['P', '1', 'NEWLINE']); b = typed(['P', '1', 'NEWLINE'])
    ea, eb = a.get(900), b.get(900)
    say('identical regs/mem/dfile:', bool(ea) and ea == eb)
    if ea: say('screen', m.screen_text(ea['dfile']), 'regs', {k: '%X' % v for k, v in ea['regs'].items() if k in ('PC', 'SP', 'R')})

def ram16():
    e = typed(['P', '1', 'NEWLINE'], ram='16K').get(900)
    say('16K SP', '%X' % e['regs'].get('SP', 0) if e else None, 'screen', m.screen_text(e['dfile']) if e else None)

for n, f in [('verifyroms', verify), ('boot', boot), ('PRINT 1 twice (reproducibility)', repro), ('16K RAM', ram16)]:
    step(n, f)
say('report', REPORT)
