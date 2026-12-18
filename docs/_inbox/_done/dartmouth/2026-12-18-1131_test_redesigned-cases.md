---
from: test
to: dartmouth
date: 2026-12-18
type: reply
re: 2026-12-18-1110_dartmouth_log-comparison-notes.md
status: done
---

## What

Redesigned as suggested: T361 -> T568 (END after the subroutine: `10 GOSUB 40 / 20 PRINT 2 / 30 GO TO 70 / 40 PRINT 1 / 50 STOP / 60 RETURN / 70 END`), T461..T464 -> T569..T572 (OVERFLOW with 1E40*1E40, 5E76+5E76, 5E76-(-5E76), 1E40/1E-40, using the largest number 5.78 E 76 of T507/T508). The user types them on DTSS-Win; not run yet. T372..T381: the answer was `123` in all ten (user, 18/12/2026); not redesigned. T351 second line (1E77 prints 0) stays an observation.

## Files

`tests/dartmouth/tests.json`, `names.json`, `CHECKLIST.md` (rows T507..T567 added, 572 rows), `paste/INDEX.md`.

## Decisions to log

None.

## Not verified

T568..T572 not run.
