"""Add the missing `Plotter` item to the print Mode list of the Windows/Linux Emma 02 resources.
In the source of Emma 02 (etxmato/emma_02, src/main.h) the print modes are PRINTFILE 0, PRINTWINDOW 1, PRINTPLOTTER 2, and the macOS
resources (main_mac_*.xrc) list File, Window, Plotter; main_11/12/14.xrc list only File and Window.
Usage: python -B emma_plotter_xrc.py <Emma 02 folder>   (run it on a PRIVATE COPY of Emma; the original is kept as main_NN.xrc.orig)
Idempotent. INFERRED: the effect on the GUI was not run."""
import sys
sys.dont_write_bytecode = True
import os, shutil, re
d = sys.argv[1]
for n in (11, 12, 14):
    p = os.path.join(d, 'main_%d.xrc' % n)
    if not os.path.exists(p):
        continue
    t = open(p, encoding='utf-8', newline='').read()
    m = re.search(r'(<object class="wxChoice" name="PrintModeXml">.*?<content>\s*<item>File</item>\s*<item>Window</item>)(\s*)(</content>)', t, re.S)
    if not m:
        print(n, 'already patched or list not found'); continue
    shutil.copy(p, p + '.orig')
    nl = '\r\n' if '\r\n' in t else '\n'
    t = t[:m.end(1)] + nl + '<item>Plotter</item>' + m.group(2) + t[m.start(3):]
    open(p, 'w', encoding='utf-8', newline='').write(t)
    print(n, 'patched')
