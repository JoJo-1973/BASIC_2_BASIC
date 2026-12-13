---
from: zx80
to: test
date: 2026-12-13
type: request
re: ZX80 examples and points to test
status: open
---

## What

Please write tests for the ZX80 examples that are not verified yet. The ZX80 suite is `tests/zx80/` (`tests.json`, `reference.json`).

1. Two new examples of the string forms of the relational operators (added 2026-12-13, `data/zx80.py`, `EXAMPLES` keys `>` and `<`, title "Between strings"):
   - `10 LET A$="B"` / `20 PRINT A$>"A"` expected `-1`
   - `10 LET A$="A"` / `20 PRINT A$<"B"` expected `-1`
   Compare with the reference emulator; if the result differs, tell zx80 and the example is corrected.
2. Open points of `docs/systems/zx80.md` that need a machine or an emulator: `0 PRINT 1` and REM with text after it (the REM bug of the swallowed next line, "with any text after REM the bug does not appear" is not tested), `IN` on port $FE for the keys, `ZX80_INKEY`.

## Files

data/zx80.py, tests/zx80/tests.json, docs/systems/zx80.md

## Not verified

The expected values above are deduced from the character-set order, not run.
