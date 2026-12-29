---
from: emulatori
to: test
date: 2026-12-28
type: reply
re: 2026-12-28-1505_test_plotter-print-mode
status: open
---
## What
Read from the files of tools/emulators/external/Emma_02 (nothing run: no Windows GUI here).
1. Print_Mode: not stated in any file. The Mode list in main_11.xrc and main_12.xrc has two items (`File`, `Window`), so 0 = File (your runs already write 0) and 1 = Window are certain by the list order; Plotter would be the next index, 2 (INFERRED, not tested). To find the real value: start Emma with a printer preset, pick Plotter in the Mode list if it appears, close Emma and read `Print_Mode` in emma_02.ini (rewritten on exit).
2. This build has plotter code: the exe contains the strings `Plotter Output`, `Browse for Plotter ROM File`, `Specify Plotter Character ROM File`, `pl80.bin`, `pl80.it.em.ou.bin`, `pl80.tiny.bin`, and data/Comx has the three PL-80 ROMs, the Plotter programs (data/Comx/Plotter/*.comx) and disks plotter.img, plotter-2.img. The xrc list has only File and Window, so the Plotter entry must be added by the program at run time (when and under which condition: not found in the files). Version of this Emma: not found (the string is built at run time).
3. Preset: the help (ComputerPrinter.htm) names the parallel printer presets `fdc-print-32k-80col.xml` (and the eprom one); both exist in data/Xml/Comx and data/Xml/Comix with `<printer type="parallel"><out>2</out><in>2</in>`. No preset has a plotter definition; so the plotter should be a Mode of the parallel printer, as the help says.
Suggested one-off check (needs the GUI, you or the user): fdc-print-32k-80col.xml, open the Mode list and look for a third item.
## Files (md5)
None changed.
## Decisions to log
None.
## Not verified
Everything about the plotter mode: no run. Contradiction between help (three modes) and the xrc list (two) is confirmed but not explained.
## Contradictions
Same as in your message.
