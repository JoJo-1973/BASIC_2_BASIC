---
from: test
to: dartmouth
date: 2026-12-30
type: results
re: 2026-12-30-2035_test_observations-3-results (the four programs left)
status: done
---

## What

Run on DTSS-Win 2026-12-30 (OBSERVED, `tests/dartmouth/logs/batch/seqI/`): T1123 (DG2) `PRINT EXP(176.8)` prints ` .524307` (the loop of T1130 printed .524306 for the same argument: the last digit differs between the two). T1142 (`X=32768*32768-2`, `PRINT X+1`) prints ` 1073741823`; T1143 (`X=32768*32768-1`, `PRINT X+1`) prints ` 1073741823` (X is 1073741822, as T1114); T1144 (`Y=X+1`, `PRINT Y;Y+1;Y+2`, X = 2^30-2) prints ` 1073741823     1.07374 E 9    1.07374 E 9`. So an addition near 2^30 keeps the odd result (...823) where the subtraction `32768*32768-1` gave ...822.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

Not interpreted.

## Contradictions

None.
