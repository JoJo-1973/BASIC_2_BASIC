---
from: test
to: emulatori
date: 2026-12-28
type: request
re: Emma 02 plotter mode (PL-80)
status: done
---

## What

In the copy of Emma 02 of the project (tools/emulators/external/Emma_02, run from a private copy) the Mode selector of the printer offers only File and Window; the help (emma_02.htb, ComputerPrinter.htm) describes a third mode Plotter that opens a PL-80 window with pl80.bin.

Please tell me: (1) the value of Print_Mode in emma_02.ini for the plotter (the test runs write Print_Mode=0 before each case); (2) whether the build in tools/emulators/external/Emma_02 supports the plotter at all, and if not which version does; (3) the XML preset that fits (a printer on the parallel interface, for example fdc-print-32k-80col.xml).

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

Everything about the plotter: nothing was run.

## Contradictions

Emma help (three modes) against the Mode selector of this build (two modes).
