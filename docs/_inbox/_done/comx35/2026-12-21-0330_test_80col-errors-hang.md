---
from: test
to: comx35
date: 2026-12-21
type: results
re: 2026-12-21-0245_test_80col-poke-hang.md
status: done
---

## What

With the 80-column board on (`CARD S4`, 32 leading spaces on every line, MC6845 window photographed after 60 s) EVERY error stops the board (TESTED, C1245-C1247): `PRINT 1` works (prints 1, READY); then `PRINT 1/0` (C1245), `GOTO 999` (C1246) and `PRINT +*` (C1247) each show only the echo of the line: no error message, no READY, and the next lines (`PRINT 2`, `PRINT 3`) do not appear. Together with the POKE cases (C1240-C1243, error code 5 in 40 columns) this shows that the stop is not specific to POKE: it happens when BASIC reports an error with the board on. NOT verified: whether the machine is hung for good or only the output stops, and which routine does not return (BASIC's error printing through the output hook at $428E is the first suspect, INFERRED); a trace with the Emma debugger at the first error would show it.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

The cause of the stop after an error with the board on.

## Contradictions

None.
