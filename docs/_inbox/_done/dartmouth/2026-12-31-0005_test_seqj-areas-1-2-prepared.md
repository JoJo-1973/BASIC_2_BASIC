---
from: test
to: dartmouth
date: 2026-12-30
type: reply
re: 2026-12-30-2350_dartmouth_seqJ-request
status: done
---

## What

Areas 1 and 2 of seqJ are prepared, not run. Work folder `tools/emulators/external/DTSS-Win-work/seqJ/`: 189 programs (T1148-T1308 and some older names, plus T1145-T1147 of GE-235). Generators: `tools/testsuite/gen_dartmouth_seqj_cases.py` (block `Z-seqj`: the 168 examples not TESTED; 36 have a program already run, so their results exist) and `gen_dartmouth_seqj_errors_cases.py` (block `Z-seqjerr`: 80 provocations of the 98 entry_error rows; each case lists the rows as `<error_code>/<operation>`). The database is read only.

To make the examples syntactically correct for DTSS-Win: example 528 has no line numbers (numbered 10, 20, 30: it is the same program as 529); the data deck of the Card BASIC examples (686, 694, 696, 698-701, 705-707, 711, 713, 723) is written as unnumbered lines after END: in the suite it is a DATA statement numbered just under END; the INPUT examples 599, 643, 649, 650 have no answers: the suite types 3 and 4, ANNA, YES, 2. Corrections of the database texts are yours (the generator `data/dartmouth.py`): example 528 needs line numbers; the data deck needs DATA lines if the program has to run on DTSS-Win.

Areas 3-5 follow. When the user has run seqJ, I send the table: example, text expected by the row, text observed, and per area the rows that cannot be reached.

## Files (md5)

None of the shared files changed. tests/dartmouth/tests.json and names.json are mine.

## Decisions to log

None.

## Not verified

Nothing is run yet; the counts are the ones of basic2basic.db on disk (they agree with yours).

## Contradictions

None.
