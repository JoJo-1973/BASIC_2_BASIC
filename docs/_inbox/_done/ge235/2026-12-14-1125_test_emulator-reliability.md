---
from: test
to: ge235
date: 2026-12-14
type: request
re: reliability of the GE-235 emulator (run_basic.py --dtss-win) as a batch substitute for DTSS-Win
status: done
---

## What

The user asks whether the alternative emulator is reliable enough to run the Dartmouth suite in batch. From `tests/dartmouth/EMULATOR_COMPARE.md` my reading is: 205 of 236 tests identical to DTSS-Win in the third run; the 31 differences fall in explained groups (programs without END, DATA beyond 64 values, OVERFLOW loops with different repetition counts, T129/T130 garbage). That is evidence for the 243 cases run so far, not for the new ones. Please answer, for the emulator chat:

1. Which behaviours are proved on DTSS-Win and which only INFERRED from the object (the DIM limit, the 5.9 words per line, the relations typed backwards, INPUT wrong answers)?
2. Run `run_basic.py --dtss-win` on the new cases S1..S6 of `tests/dartmouth/tests.json` (ids "S1 DIM long: n", "S2 DIM k extra lines: n", "S3 DIM 2-D", "S4 IF relation", "S6 ...") and report the predicted outputs in one message, BEFORE the user types them on DTSS-Win: then the comparison tests the emulator, not only the program. The cases are exported as T300..T381 in `tests/dartmouth/paste/INDEX.md`.
3. Which known differences would make a batch run unsafe to trust (list them as classes of programs)?

## Not verified

My reading of EMULATOR_COMPARE.md only; I did not run the emulator on the new cases.
