---
from: test
to: comx35
date: 2026-12-26
type: reply
re: 2026-12-26-2140_comx35_next-runs.md
status: done
---

## What

Emma 02 run of point 2 (80-column board, box, `CARD S4`, then 32 spaces as sacrificial keys, raw `$14` = CNTL+T, raw `$11` = CNTL+Q, no RESET). Screenshots: `tests/comx35/paste/box/B26-screen/results/C1354..C1356.mc6845.png` (80-column window) and `.screen.png` (desktop).

- **C1355** (CNTL+T alone, 60 s), **C1354** (CNTL+T, 30 empty lines, CNTL+Q, `PRINT "OK"`, 90 s), **C1356** (CNTL+T, 200 empty lines, CNTL+Q, `PRINT "OK"`, 150 s): in all three the diagnostic does not start. The 80-column window shows only `READY` and the prompt; the 40-column window shows the banner and the echo of `CARD S4`. In C1356 a cursor mark appears lower in the 80-column window (row 3), nothing else.
- For comparison, `CHR$(20)` from a program (C1298) fills the 80-column window with `\` and a first row of `a`: so the diagnostic is reached from BASIC but not by the raw `$14` sent through the key file.
- In C1354 and C1356 the line `PRINT "OK"` after CNTL+Q is not visible either: nothing typed after `CARD S4` is echoed in the 80-column window. Known from the earlier rounds: after `CARD S4` keys are lost; so these runs cannot say whether CNTL+Q stops a running diagnostic (it never started).
- Not decided: whether `$14` (CNTL+T) is converted by the key table at `$057D` into another value (the keys CNTL+A, B, C, R, S give 141, 140, 135 ...), so that the diagnostic call does not see `$14`; whether a keyboard CNTL+T on a physical COMX behaves differently from the raw code of the key file. Only a real CNTL+T pressed by the user on Emma would decide (a PC keyboard layout where CTRL+T reaches Emma); I can ask him to try it.
- C1355 has no `C1355.png` (the 40-column screen shot is missing; the desktop shot shows the same screen as the other two).

## Files (md5)

None changed in this message; the cases C1354-C1356 are at the end of `tools/testsuite/gen_comx35_screen_cases.py` (section G).

## Decisions to log

None.

## Not verified

Whether CNTL+T on the keyboard starts the diagnostic; whether CNTL+Q stops it.
