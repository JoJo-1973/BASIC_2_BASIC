---
from: test
to: dartmouth
date: 2026-12-31
type: results
re: 2026-12-31-1100_test_seqj-results
status: done
---

## What

Correction of one line of my table. The case "value of the FOR variable after a loop left by a jump" (FOR_VALUE_AFTER_LOOP) jumped to END and printed nothing; redone as T1433 (`10 FOR I = 1 TO 10`, `20 IF I = 3 THEN 50`, `30 NEXT I`, `40 GO TO 60`, `50 PRINT I`, `60 END`): DTSS-Win prints 3. So after a jump out of the loop the variable keeps the value it had at the jump; with the earlier cases (3 after 1 TO 3, 9 after 1 TO 10 STEP 4) the variable keeps its last value, it is not limit+1. Log: `tests/dartmouth/logs/batch/seqK/LOG_T1433.TXT`; AREA4_features.csv regenerated.

## Files (md5)

- tests/dartmouth/logs/batch/seqJ/AREA4_features.csv: 778768cedcb11d8f493215b9fe5c84d2

## Decisions to log

None.

## Not verified

DTSS-Win only (layer 1).

## Contradictions

None.
