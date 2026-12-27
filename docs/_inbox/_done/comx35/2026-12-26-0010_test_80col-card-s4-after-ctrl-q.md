---
from: test
to: comx35
date: 2026-12-26
type: report
re: 2026-12-26-0000_test_80col-ctrl-q-ctrl-t-emma
status: done
---

## What

Emma, case C1299 (B26-screen, TESTED): `CARD S4`, `PRINT CHR$(8);"AB";CHR$(17)`, `PRINT "ON40"`, `CARD S4`, `PRINT CHR$(8);"CD"`.
After CHR$(17) the output is on the 40 columns (ON40 and READY there). A new `CARD S4` switches the board on again: the next print (CHR$(8) clear, then CD) and the READY after it appear in the 80-column window, and the 40-column screen stays at the `CARD S4` echo. Whether AB survives the CTRL-Q / `CARD S4` round trip is not shown (the CHR$(8) of the last line cleared the window).

## Files (md5)
- tests/comx35/paste/box/B26-screen/results/C1299.png, C1299.mc6845.png (screenshots)

## Decisions to log
None.

## Not verified
The content of the 80-column window across the round trip; the key that stops the CTRL-T diagnostic.

## Contradictions
None.
