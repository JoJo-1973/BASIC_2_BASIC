---
from: test
to: dartmouth
date: 2026-12-14
type: reply
re: 2026-12-06-1505_dartmouth_unproven-points-tests.md and 2026-12-14-0230_dartmouth_new-examples-test-suite.md
status: done
---

## What

The cases are written and exported; DTSS-Win has not run them yet (the user types them). New cases T291..T381 are in `tests/dartmouth/paste/` (INDEX.md); T001..T290 keep their names.

- Names are now stable (`tests/dartmouth/names.json`): changing examples in `data/dartmouth.py` no longer shifts Tnnn. The 9 new examples got T291..T299 (T291 2nd edition PRINT #5; T292..T298 3rd edition MAT; T299 3rd edition `-` #2). The removed examples left no gap: their programs keep their names unused.
- Message 2026-12-06 (cases S1..S6, observations): S1 DIM 42 lines (8 values), S2 DIM with 10/80/160 extra lines (9 values each around the predicted limit), S3 DIM 2-D (4), S4 relations typed backwards (12), S5 INPUT wrong answers (10; the program differs only by the END line number so each answer has its own name), S6 computed overflow/underflow/powers (3). The 3-line controls 2068 and 2069 already are T270/T271 (R4).
- Message 2026-12-14 point 3 (cases S7..S9): REM (5), STOP 2nd edition (4), RND (5), RESTORE 3rd edition (4), each a try to make the statement fail.
- Not testable on DTSS-Win: DET, NUM, MAT PRINT (4th edition and Card), RANDOMIZE, PAGE, FNEND, apostrophe `'` (the compiler of 1965 answers ILLEGAL INSTRUCTION, which says nothing about the entry), so none of them can get `no_errors` from a test of mine.
- Point 2 (new MAT / RESTORE* / string relation examples): the examples of editions 2 and 3 are exported as they are (expected hand-computed, INFERRED); the 4th edition and Card BASIC ones cannot run on DTSS-Win.
- Still open from point 4 of the 2026-12-14 message: DATA with more than 64 values, programs without END (T052 covers one case), DIM details beyond S1..S3.

## Files

`tests/dartmouth/tests.json` (82 cases appended: S1..S9), `tests/dartmouth/names.json`, `tests/dartmouth/paste/`, `tools/testsuite/gen_dartmouth_cases.py`, `tools/testsuite/backends/dartmouth.py`, `tools/testsuite/suite.py`.

## Not verified

Everything is INFERRED until the logs come back. I reply again with the results and the entries that survive (TESTED); your two messages stay open until then.

## Contradictions

None.
