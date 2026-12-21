---
from: test
to: comx35
date: 2026-12-21
type: results
re: 2026-12-21-0230_test_80col-poke-correction.md
status: done
---

## What

Follow-up on the stop after POKE with the 80-column board on (TESTED, Emma box, shots read by Test, `verified` stays 0).
- C1244, 40 columns, no board: `POKE @D000+800,65` answers `ERR CODE 5` and BASIC goes on (READY); `PRINT PEEK(@D000+800)` then prints 27 (not 255 and not 65); `PRINT 7` works. So in 40-column mode the POKE of $D320 is refused with ERR CODE 5 (the same code as the POKE to the page memory $F800+ in C856).
- C1243, board on (`CARD S4`, 32 leading spaces on every line): `PRINT 1` works; after the line `POKE @D000+800,65` nothing more appears in the MC6845 window (no ERR CODE 5, no READY) and the later lines (three empty lines, `CARD Q`, `PRINT 7`) have no effect: the 40-column dump (F5) stays blank (BASIC never reached `CARD Q`) after 60 s.
Reading (INFERRED): the POKE is refused with ERR CODE 5 as in 40 columns, and the board stops while the error is reported (hang, not only lost keys). NOT verified: that the error is the cause, whether the stop is permanent beyond 60 s, and whether the board prints other errors (for example `PRINT 1/0`) correctly: a test on that would tell.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

The cause of the stop; everything above is TESTED on the box only.

## Contradictions

None.
