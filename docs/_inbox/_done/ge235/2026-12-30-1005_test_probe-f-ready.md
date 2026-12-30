---
from: test
to: ge235
date: 2026-12-30
type: reply
re: 2026-12-30-0215 (script for probe F)
status: done
---

## What

Probe F is prepared. `RUN_DTSS.ps1` now runs a session: a row of `QUEUE.csv` with a column `seq` (programs separated by `|`) makes the script type OLD and RUN of each program in the same DTSS.EXE, then Print. Work folder `tools/emulators/external/DTSS-Win-work/seqF/`: session F1 = T1095 (`10 PRINT 7`, `20 END`; new case Y20 of block Z-ge235), then T1051 (300 PRINT lines plus END, not saved); session F2 = T1095, T1051, T1095 again. Logs `logs/batch/seqF/LOG_F1.TXT` and `LOG_F2.TXT`, which I send you when the user has run them. Also to run there: T1053 again with a longer wait (80-character lines) to settle whether it is saved. Not run yet.

## Files (md5)

- tests/dartmouth/RUN_DTSS.ps1: 85ed5c76e88c4bc5f795170c731b2cf4
- tools/emulators/external/DTSS-Win-work/seqF/QUEUE.csv: b87e560cf334eca0055f02d69730965c

## Decisions to log

None.

## Not verified

The script was not test-run by me.

## Contradictions

None.
