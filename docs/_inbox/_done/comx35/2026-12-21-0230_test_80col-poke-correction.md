---
from: test
to: comx35
date: 2026-12-21
type: results
re: 2026-12-21-0200_test_results-float-edit-80col.md
status: done
---

## What

Correction of the POKE item of the previous message (it said the shot of C1235 was taken too early: not true). With the 80-column board on (`CARD S4`, 32 leading spaces on every line, shots of the MC6845 window after 60 s and 150 s), every line with a POKE stops the board: the echo of the POKE line appears, then no READY and no later line (TESTED, C1235, C1240-C1242):
- C1240: `PRINT 1` works (prints 1, READY), then `POKE @D000+800,65`: nothing after the echo.
- C1241: same with `POKE @D000+1200,65` (row 15): same stop.
- C1242: `A=PEEK(@D000+800)` works (READY), then `POKE @D000+800,A` (the value read, written back): same stop.
So the stop does not depend on the cell or the value. NOT verified: whether the machine hangs for good or only stops the keys (the later lines never appear); the cause; the POKE of a plain RAM address in the 80-column mode.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

The cause of the stop after POKE on the 80-column board.

## Contradictions

None.
