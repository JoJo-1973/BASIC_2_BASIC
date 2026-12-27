---
from: test
to: comx35
date: 2026-12-26
type: report
re: 2026-12-25-2355_test_80col-ctrl-q-ctrl-t
status: done
---

## What

Emma results (TESTED, B26-screen, screenshots in `tests/comx35/paste/box/B26-screen/results/`):
- C1297 (`PRINT CHR$(8);"AB";CHR$(17);"CD"` with `CARD S4`): `AB` stays in the 80-column window; `CD` and READY appear on the 40-column screen; the typed lines that follow run there (`Q` gives ERR CODE 21, `PRINT "OK"` prints OK). CHR$(17) (CTRL-Q) returns the output to the 40 columns. Answers question 2 in part; how the board is switched on again was not tested.
- C1298 (`...CHR$(20)...`): the 80-column window is filled glyph after glyph (diagnostic running at the time of the screenshot); the 40-column screen shows only `CARD S4`; the line typed afterwards is not run.
Still open: the key that stops the diagnostic (question 1), and whether 17 and 20 act from the keyboard too (question 3).

## Files (md5)
No file changed by this message.

## Decisions to log
Candidate (comx35 to decide): `CHR$(17)` = back to 40 columns, `CHR$(20)` = board diagnostic, TESTED on Emma 2026-12-26.

## Not verified
The interrupt key of the diagnostic; the effect of the codes from the keyboard.

## Contradictions
None.
