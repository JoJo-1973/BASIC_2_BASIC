"""Scripted run of SIMH AltairZ80 (INFERRED tooling, 2026-12-27).

A run = a flat SIMH script: setup commands, then for each step `expect "<pattern>"`, `go`, `send "<text>"`
(no nested DO: SIMH allows only about 20 nested levels). `set sio nosleep` is needed: without it the simulator
sleeps after each console status check and a step takes about 3 s of wall time.
The simulator is a private build (`make altairz80` in a scratch copy of tools/emulators/external/Open-SIMH);
its path is in the environment variable SIMH_BIN.
"""
import os, re, subprocess, tempfile, shutil

SIMH_BIN = os.environ.get('SIMH_BIN') or shutil.which('altairz80') or shutil.which('altairz80.exe') or 'altairz80'   # set SIMH_BIN to the full path of the simulator
SIO_88 = ['set sio port=00/0/40/1/2/F/0/F', 'set sio port=01/0/0/0/0/F/0/T']  # 88-SIO on ports 0 and 1 (status bit 7 = 0 output ready, bit 0 = 0 input ready)
BASE = ['set cpu 8080', 'set sio upper', 'set sio ansi', 'set sio nosleep']


def esc(t):
    return t.replace('\\', '\\\\').replace('"', '\\"').replace('\r', '\\r').replace('\n', '\\n').replace(
        '\x03', '\\x03').replace('\x0f', '\\x0f').replace('\x1b', '\\x1b').replace('\x7f', '\\x7f')


def run(image, steps, setup=(), tail=('exit',), timeout=60, loadaddr=0, workdir=None):
    """steps: [(pattern to wait for, text to send after it)]; text '' sends nothing.
    Returns dict: rc (124/137 = timeout), log (console text, CR removed), out (simulator stdout)."""
    d = workdir or tempfile.mkdtemp(prefix='simh_')
    os.makedirs(d, exist_ok=True)
    img = os.path.join(d, 'image.bin')
    shutil.copy(image, img)
    log = os.path.join(d, 'console.log')
    if os.path.exists(log):
        os.remove(log)
    b = list(setup) + ['d sr 8', 'set console log=console.log', 'load image.bin %d' % loadaddr, 'reset']
    for pat, txt in steps:
        b += ['expect "%s"' % esc(pat), 'go']
        if txt:
            b.append('send after=1000 "%s"' % esc(txt))
    b += list(tail)
    ini = os.path.join(d, 'main.ini')
    open(ini, 'w').write('\n'.join(b) + '\n')
    try:
        p = subprocess.run(['timeout', '-s', 'KILL', str(timeout), SIMH_BIN, 'main.ini'], cwd=d, stdin=subprocess.DEVNULL,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout + 10)
        rc, out = p.returncode, p.stdout.decode(errors='replace')
    except subprocess.TimeoutExpired:
        rc, out = -1, ''
    txt = open(log, 'rb').read().decode(errors='replace').replace('\r', '') if os.path.exists(log) else ''
    txt = re.sub(r'^Logging to file.*\n', '', txt, flags=re.M)
    return {'rc': rc, 'log': txt, 'out': out, 'dir': d}


def examine(out, name):
    """Value(s) printed by `e <name>` or `e a-b` in the simulator output: {address or register: value}."""
    return {m.group(1): m.group(2) for m in re.finditer(r'^([0-9A-Z]+):\t([0-9A-F]+)$', out, re.M)}
