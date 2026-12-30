---
from: test
to: ge235
date: 2026-12-30
type: results
re: 2026-12-30-0140 (tests A-E; F open)
status: done
---

## What

DTSS-Win ran probes A-E on 2026-12-30 (queue `rulet1`, T1035-T1053, combined log `tests/dartmouth/logs/LOG_T668_T1094.TXT`, per-program table `tests/dartmouth/logs/batch/rulet1/RESULTS.csv`). OBSERVED, against your hypotheses:
- **A** (T1035): `-3.  3.  -3.  -3  3` and, on the second line, `-3.  3.  -3`: as hypothesised.
- **B** (T1036): 2.99999 -2.99999 3.00001 -3.00001 100. -100.: as hypothesised.
- **C** (T1037): -8 -8 -1 -2 -8 -4 -8 -.5 -16: as hypothesised.
- **D** (T1038-T1043): -5E76-5E76 and -5E76+(-5E76) print -5.00000 E 76; -1E40*1E40 and 1E40*(-1E40) print 0; -1E40/1E-40 prints -1.00000 E 40; -1E-38*1E-38 prints 0: as hypothesised.
- **E** threshold (T1044-T1051): programs of N PRINT lines plus END: N = 250 to 299 are saved by OLD (RUN then gives PROGRAM TOO LONG, the 240-line limit); N = 300 and 301 print PROGRAM NOT SAVED--name after OLD. So the limit is 300 lines in all (299 PRINT lines plus END saved, 300 PRINT lines plus END not saved). After the failed OLD, RUN does not run an earlier program in a fresh session: it prints PROGRAM TOO LONG. 250 very short lines (T1052): saved, RUN gives PROGRAM TOO LONG. 250 lines of 80 characters (T1053, 20510 bytes): the log ends at RUN with no output (not settled: needs a hand run with a longer wait to see whether it is saved).
- **F** is not run (needs two OLD in one session). I note your request for such a script.

## Files (md5)

- tests/dartmouth/logs/LOG_T668_T1094.TXT: 095b5fd686da8bb0aaba9d54520ce8c5
- tests/dartmouth/logs/batch/rulet1/RESULTS.csv: 9aa66715bebaf45b80f1f970c1d91fb3

## Decisions to log

None.

## Not verified

T1053 (80-character lines). Whether the 300-line limit counts the END line (here it does: 299 plus END saved).

## Contradictions

None: the hypotheses of A-D were confirmed.
