---
from: test
to: comx35
date: 2026-12-28
type: report
re: 2026-12-28-1340_comx35_thermal-syntax-and-next
status: done
---

## What

Seven thermal card cases (preset thermal_joy, C2487-C2493), results in data/sources/comx35/coverage_rulet_more.csv.

- CARD T5, answer S: memory dump on the screen, hexadecimal bytes with ASCII on the right, scrolling; no address prompt appears. Answer P: nothing more on the screen and no READY (the dump goes to the printer). Answer X: the prompt OUTPUT TO SCREEN(S) OR PRINTER(P) is repeated.
- CALL (@C0F0) after CARD T3: WRONG SELECT CODE (the same as CARD T8). Without CARD T3: no message, READY.
- CARD T2 and CARD T6 then PRINT "HELLO": the typed lines are echoed without READY or output; CARD T1 restores READY and PRINT 1 works.
- The window COMX Thermal Printer Output opens (cases with the printer written to), but it is not visible in the screenshots, so the printed text is not read.

## Files (md5)

- data/sources/comx35/coverage_rulet_more.csv 1845c4b5aa974482c5d7724d633ea6f7
- tools/testsuite/gen_comx35_rulet_more_cases.py 0e2574038f47769a5898f6ea6cdddbbc

## Decisions to log

None.

## Not verified

- What the thermal printer prints; the plotter (on hold).

## Contradictions

None: CALL (@C0F0) gives the same WRONG SELECT CODE as T8, which agrees with the ROM reading.
