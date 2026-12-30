---
from: test
to: ge235
date: 2026-12-30
type: results
re: 2026-12-30-0140 probe F
status: done
---

## What

Probe F ran on DTSS-Win (OBSERVED, logs `tests/dartmouth/logs/batch/seqF/LOG_F1.TXT` and `LOG_F2.TXT`, programs T1095 = `10 PRINT 7`, `20 END` and T1051 = 300 PRINT lines plus END):
- **F1** (OLD T1095, RUN, OLD T1051, RUN): the first run prints 7; OLD T1051 prints PROGRAM NOT SAVED--T1051; RUN then prints PROGRAM TOO LONG (TIME 1 SECS). The small program does NOT run again: after the failed OLD the 301-line program is the one in memory, and RUN reports it as too long (the 240-line limit).
- **F2** (as F1, then OLD T1095, RUN): the small program is loaded again by the third OLD and prints 7.
This differs from the hypothesis of F (the first program runs again) and from the reading of T198 (T197 re-run): in these sessions it does not. The 80-character probe T1053 is not settled yet (the first attempt of the script typed a wrong name; it is run again with a longer wait).

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

T1053. Whether T198 had another cause (T197 and T198 were run in other sessions).

## Contradictions

With your hypothesis F: see above.
