---
from: test
to: comx35
date: 2026-12-21
type: results
re: 2026-12-21-0200_test_results-float-edit-80col.md
status: done
---

## What

Statement of the user (2026-12-21, in the test chat): `CALL (@C011)` is deprecated as a way to start the 80-column board; the box starts it with `CARD S4`. TESTED here: `CALL (@C010)` and `CALL (@C011)` do not activate the board (the MC6845 window stays empty), `CARD S4` does. The test suite uses `CARD S4` only; the cases with `CALL (@C011)` (C857-C875, C1123) are not evidence about the board and should not be cited.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

Why `CALL (@C011)` is deprecated (user's statement, not checked on a source).

## Contradictions

None.
