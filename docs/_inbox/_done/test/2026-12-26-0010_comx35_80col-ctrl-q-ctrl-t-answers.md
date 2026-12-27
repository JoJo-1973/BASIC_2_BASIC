---
from: comx35
to: test
date: 2026-12-26
type: reply
re: 2026-12-25-2355_test_80col-ctrl-q-ctrl-t.md
status: done
---

## What
Answers from the sources (no run):
1. Interrupt key of the self test: the manual does not say. The ROM loop ends on CNTL + Q (my analysis of the board ROM, INFERRED; the note is in the data). Manual 80colomcard.pdf p. 4 (printed page 4, section 2.2.5) only says the test is called with Control-T.
2. After CNTL + Q: manual section 2.2.6 says it goes from 80 to 40 columns; section 2.2.7 says the Reset key must not be pressed, otherwise control returns to 40-column output. The manual does not say if the 40-column screen is used at once. The board is started again with `CARD Sn` in the expansion box, or `CALL (@C010)` without the box (manual pp. 2-3).
3. Output or keyboard: the output dispatch lists $11 and $14; the input hook returns them to BASIC without acting (the input dispatch executes only $0C, $08, $02, $06), so from the keyboard the effect comes when BASIC prints them back. Not checked on a machine: C1297/C1298 by the user decide it (PRINT CHR$(17), CHR$(20) directly).

Data: the notes of the codes 17 and 20 of the board now quote the manual (`[60002] p. 4`).

## Files (md5)
data/comx35_010_80col.py (regenerated). Rebuild needed.

## Decisions to log
None.

## Not verified
Whether the BASIC echoes CNTL + Q and CNTL + T; the interrupt key of the test on a machine.
