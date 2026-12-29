"""Interactive SIMH AltairZ80 session with an Altair BASIC (INFERRED tooling, 2026-12-27).

  python simh_play.py 8k20            Altair 8K BASIC 2.0   (88-SIO)
  python simh_play.py 10              Altair BASIC 1.0      (88-SIO)
  python simh_play.py 10-2sio         Altair BASIC 1.0      (88-2SIO)
  python simh_play.py 8k20 --auto     answers the start questions for you (memory size: default, SIN-COS-TAN-ATN: Y)
  python simh_play.py 8k20 --log s.txt   also writes the console to a file

You type in the console window. CTRL+E stops the simulator (prompt `sim>`: `c` continues, `e 0-ff` shows memory,
`e PC` a register, `quit` ends). BASIC editor of 2.0: `_` deletes a character, `@` the line, CTRL+C breaks, CTRL+O hides output.
The simulator program is `altairz80` (`altairz80.exe` on Windows), a build of tools/emulators/external/Open-SIMH
(`make altairz80`, or CMake on Windows); give its path with --simh or the environment variable SIMH_BIN, or put it on PATH.
The images are taken from data/sources/altair/ (tape files) and converted in a temporary folder; nothing is written in the project.
"""
import sys
sys.dont_write_bytecode = True   # no __pycache__ in the project folder
import argparse, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.abspath(os.path.join(HERE, '..', '..', '..', 'data', 'sources', 'altair'))
SIO88 = ['set sio port=00/0/40/1/2/F/0/F', 'set sio port=01/0/0/0/0/F/0/T']
VERS = {
    '8k20': dict(tap='8K BASIC Ver 2-0.tap', kind='mits', sio=SIO88,
                 auto=[('MEMORY SIZE?', '\r'), ('STRING SPACE?', '\r'), ('SIN-COS-TAN-ATN?', 'Y\r')]),
    '10': dict(tap='BASIC Ver 1-0.tap', kind='raw', sio=SIO88, auto=[('MEMSIZ?', '\r'), ('WANT SIN-COS-ATN?', 'Y\r')]),
    '10-2sio': dict(tap='BASIC Ver 1-0 for 2SIO.tap', kind='raw', sio=[], auto=[('MEMSIZ?', '\r'), ('WANT SIN-COS-ATN?', 'Y\r')]),
}


def esc(t):
    return t.replace('\\', '\\\\').replace('"', '\\"').replace('\r', '\\r')


def image(v, out):
    d = open(os.path.join(SRC, v['tap']), 'rb').read()
    if v['kind'] == 'raw':                       # 27 NUL + sync 6A, then a memory dump loaded at 0
        assert d[:27] == bytes(27) and d[27] == 0x6A
        open(out, 'wb').write(d[28:])
    else:                                        # MITS checksum tape: use the converter of this folder
        subprocess.run([sys.executable, os.path.join(HERE, 'mits_tap2bin.py'), os.path.join(SRC, v['tap']), out],
                       check=True, stdout=subprocess.DEVNULL)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('version', choices=sorted(VERS))
    ap.add_argument('--simh', default=os.environ.get('SIMH_BIN'))
    ap.add_argument('--auto', action='store_true')
    ap.add_argument('--log')
    a = ap.parse_args()
    exe = a.simh or shutil.which('altairz80') or shutil.which('altairz80.exe')
    if not exe or not os.path.exists(exe):
        sys.exit('altairz80 not found: give --simh <path> or set SIMH_BIN (see the top of this file)')
    v = VERS[a.version]
    d = tempfile.mkdtemp(prefix='simh_play_')
    image(v, os.path.join(d, 'image.bin'))
    ini = ['set cpu 8080', 'set sio upper', 'set sio ansi', 'set sio nosleep'] + v['sio'] + ['d sr 8']
    if a.log:
        ini.append('set console log=%s' % os.path.abspath(a.log).replace('\\', '/'))
    ini += ['load image.bin 0', 'reset']
    if a.auto:
        for pat, txt in v['auto']:
            ini += ['expect "%s"' % esc(pat), 'go', 'send after=1000 "%s"' % esc(txt)]
    ini += ['go']
    open(os.path.join(d, 'play.ini'), 'w').write('\n'.join(ini) + '\n')
    print('Console: type here. CTRL+E stops the simulator (sim> prompt), `quit` ends.')
    subprocess.call([exe, 'play.ini'], cwd=d)
    shutil.rmtree(d, ignore_errors=True)


main()
