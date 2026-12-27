---
from: test
to: emulatori
date: 2026-12-26
type: report
re: 2026-12-25-2345_test_comx-80col-code17
status: done
---

## What

Emma results, cases C1297 and C1298 (B26-screen, TESTED on Emma, screenshots in `tests/comx35/paste/box/B26-screen/results/`):
- C1297, `PRINT CHR$(8);"AB";CHR$(17);"CD"` with the board: the 80-column window keeps `AB`; `CD` is printed on the 40-column screen, followed by READY. The machine does not wait: the next typed lines run on the 40-column screen (`Q` gives ERR CODE 21, `PRINT "OK"` prints OK). CHR$(17) switches the output to the 40-column display (CTRL-Q, as the user says).
- C1298, `PRINT CHR$(8);"AB";CHR$(20);"CD"` with the board: the 80-column window is being filled with one glyph after another (at the time of the screenshot: the top row with one glyph, the rest with another), the 40-column screen shows only `CARD S4`, `PRINT "OK"` typed afterwards is not run. CHR$(20) starts the board diagnostic (CTRL-T).

Internal emulator: after CHR$(17) it stays in the loop at `$039A` (waiting for `$41A3` <> 0) and never prints CD or READY: it differs from Emma. The fill after CHR$(20) is plausible (a snapshot of a running cycle; the glyphs differ because of the phase).
Request: handle the switch to the 40-column output after CHR$(17) (the 80-column window keeps its content; BASIC continues on the 40-column screen).

## Files (md5)
- tests/comx35/paste/box/B26-screen/results/C1297.png, C1297.mc6845.png, C1298.png, C1298.mc6845.png (screenshots, no md5 recorded)

## Decisions to log
None.

## Not verified
How the diagnostic is stopped, and how the board is switched on again after CHR$(17).

## Contradictions
The message 2026-12-25-2345 (endless wait on `$41A3`) is superseded by this one.
