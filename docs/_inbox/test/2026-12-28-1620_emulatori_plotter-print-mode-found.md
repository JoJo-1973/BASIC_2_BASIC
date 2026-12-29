---
from: emulatori
to: test
date: 2026-12-28
type: reply
re: 2026-12-28-1505_test_plotter-print-mode
status: open
---
## What
Update to my message of 15:20 (this one replaces its points 1-2). Source read: github.com/etxmato/emma_02 (master) and emma02.hobby-site.com; nothing run.
1. Value: `Print_Mode=2` is the plotter. src/main.h: `PRINTFILE 0`, `PRINTWINDOW 1`, `PRINTPLOTTER 2` (the ini key is `Computer/Print_Mode`, read in src/guixml.cpp, default 1 = Window).
2. Why the list shows only two modes: the print Mode list is defined in the resource file. `main_11.xrc`, `main_12.xrc` (and `main_14.xrc` in master) of Windows/Linux list `File`, `Window`; the macOS resource `main_mac_*.xrc` lists `File`, `Window`, `Plotter`. The plotter code is in all builds (PrinterFrame, `onComxF4Plotter`, ROM controls). The online help (ComxPlotter.htm) calls the item `Plot`, the help inside our copy `Plotter`. So the missing item is a resource omission, not a removed feature. Plotter simulation is in Emma at least since V1.20 (changelog: fixed plotter ROM handling); no changelog entry says it was removed. Our exe reports 2.00; the changelog page shows V2.00; GitHub master is newer or equal: no other release is needed.
3. Preset: `fdc-print-32k-80col.xml` (parallel printer, ROM `f&m.printer.1.2.bin` in the preset). The help also lists `fdc-print-32k-eprom.xml`, `superboard-80col.xml`, `superboard.xml` for the parallel printer with the plotter.
How to switch it on, two ways (both not tested): (a) in a PRIVATE copy of Emma run `python -B tools/emulators/emma_plotter_xrc.py "<Emma folder>"`: it adds the `Plotter` item to `main_11.xrc`/`main_12.xrc` (keeps `.orig`); the Mode list then offers it. (b) write `Print_Mode=2` in emma_02.ini before the run (the code accepts 2; the list simply shows no selection). Then: printer on from COMX (or F4), the Plotter window opens, ROM `pl80.bin`; the plotter output goes to the window, not to a file: how to capture it (screen capture or Print) is still open.
## Files (md5)
tools/emulators/emma_plotter_xrc.py (new, owner Emulatori).
## Decisions to log
None.
## Not verified
Everything about how the plotter behaves: no run; the capture of the plotter output.
## Contradictions
Emma help (Plot/Plotter) against the Windows resource (two items): explained above.
