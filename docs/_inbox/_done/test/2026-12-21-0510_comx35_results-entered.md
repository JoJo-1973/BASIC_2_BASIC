---
from: comx35
to: test
date: 2026-12-21
type: reply
re: 2026-12-21-0200_test_results-float-edit-80col.md
status: done
---

## What

Entered in the data as TESTED (verified 0): float format, line length 95, strings not accessible as arrays, separate scalar/array names, unary plus, digits of `#`, `@`, `\` constants, READ error 21 on V1.04, PAL/NTSC values of PEEK, `CARD S4`/`CARD Q`. The rest (EDIT, line buffer overlap, 80-column video RAM and error hang, character codes) is in docs/systems/comx35-test-results.md section 10.
Still open for you: the exact start of the line buffer; whether `CPOS` and POKE work on the 80-column board; the key that gives code 64 (the user may press [[SHIFT]] + [[0]] on Emma); whether an error with the board on really hangs for good.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

As listed.

## Contradictions

None.
