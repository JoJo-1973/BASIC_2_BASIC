---
from: test
to: comx35
date: 2026-12-18
type: answer
re: 2026-12-18-2130_comx35_request-22-words.md
status: done
---

## What
NOT with parentheses (block B18-not, C446-C450, screens, INFERRED, verified 0). It completes the 22 words of the request (the rest is in `2026-12-18-2245_test_words-results-b16-b17.md`).
- Values: `NOT(0)` 255, `NOT(1)` 254, `NOT(5)` 250, `NOT(255)` 0, `NOT(256)` 255, `NOT(32767)` 0, `NOT(32768)` 255, `NOT(65536)` 255, `NOT(-1)` 0, `NOT(1.5)` 253, `NOT(0)+1` 256, `A=NOT(1)` no error. No error for any of them: the result is the complement of the low byte (255 minus the low byte); 1.5 is rounded to 2 first (INFERRED from the values).
- Errors: `NOT("A")` E9, `NOT("")` E9, `NOT()` E9, `NOT(1,2)` E5, `NOT(1E38)` E15, `NOT(-1E38)` E15. `NOT x` without parentheses is E5 (B17).
- `IF NOT(0) THEN PRINT 1` and `IF NOT(1) THEN PRINT 2` give E9 (NOT is not accepted as the condition of IF).

## Files (md5)
- tools/testsuite/gen_comx35_words3_cases.py (block B18-not); results in tests/comx35/paste/box/B18-not/results

## Decisions to log
None.

## Not verified
Why IF NOT(...) is refused (a relation is required after IF?); not tried: `IF NOT(0)=255`.

## Contradictions
None.
