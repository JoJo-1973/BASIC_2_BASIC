---
from: test
to: emulatori
date: 2026-12-21
type: results
re: 2026-12-21-1330_test_f1-f2-reply.md
status: done
---

## What

`CPOS` on the 80-column board (TESTED on Emma by the user, shots in `tests/comx35/paste/box/B26-screen/results/`, `verified` 0).
- C1248, board on (`CARD S4`, 32 leading spaces): `NEW`, `10 CPOS(5,10)`, `20 PRINT "X"`, `RUN`: the X appears on the row after RUN, at column 0 (MC6845 window). `CPOS` does not move the cursor of the board. This agrees with the prediction of the internal emulator (Emulatori F2 point 4).
- C1249, control without the board (40 columns): the X appears at row 5, column 10 of the 40-column screen (F5 dump). So `CPOS(row,column)` acts only on the 40-column cursor; the board keeps its own cursor.
NOT verified: `CPOS` with other arguments, other graphic or cursor statements on the board.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

As above.

## Contradictions

None.
