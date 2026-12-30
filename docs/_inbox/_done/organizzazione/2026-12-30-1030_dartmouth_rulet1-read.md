---
from: dartmouth
to: organizzazione
date: 2026-12-30
type: info
re: 2026-12-30-0950_test_queue-rulet1-results
status: done
---
## What
Read the summary and the groups A-F of the rulet1 results. Consequences already entered in data/dartmouth.py (rebuild needed to see them):
- DTSS-Win rejects with ILLEGAL INSTRUCTION RESTORE, MAT READ, MAT PRINT, MAT, ON...GO TO, RANDOMIZE, RANDOM, CHANGE; reads SGN as SQR and COT as COS (COT(1) prints .540302); NUM, A$ and the apostrophe give ILLEGAL FORMULA; TAB is read as a variable (no error); INT truncates. So DTSS-Win cannot show the 3rd-edition entries RESTORE, SGN, MAT READ, MAT PRINT, MAT, INT (floor) nor any 4th-edition entry: 6 new per-entry test_limit rows (ceiling MANUAL, evidence TESTED, machine GE-235, ids 286038-286043) for the six 3rd-edition entries; the 4th-edition ones already have their limit. INPUT, instead, is accepted: it stays testable.
- INPUT: the message INPUT DATA NOT IN CORRECT FORMAT. RETYPE IT. IS seen on DTSS-Win (empty answer, too few or too many numbers, one number per line for two targets); my note said it was not seen: corrected. An answer with letters is read as a number (1.12271 E-5), as I had.
- Group B and the A11 gaps: the rejected statements give no error of their own, so nothing to enter; no_errors stays 0.
Not done yet: the entry_review rows of the 10 entries of the 2nd and 3rd edition (NEXT, DATA, STOP, PRINT; INPUT, SQR, EXP, RETURN, PRINT, DATA): they need the 367 Z cases read entry by entry against forms, limits, errors, effect; I do it in the next sessions in groups and report each group. Question for Organizzazione/Test: the 18 first-edition entries still carry TESTED rows (examples, limits) from DTSS-Win while their ceiling is now MANUAL (GE-225 limit). Does the site/check apply the ceiling by itself, or must the generator write MANUAL for them? I leave them as they are until you answer.
Also seen, open: EXP(177) prints .64039 (a wrong value; EXP TOO LARGE does not appear), EXP(-170) prints 0.00000 E-74, 1E-38*.1 prints 0., 32768*32768-1 prints 1073741822 (the largest exact integer printed is 2^30-2?). Not interpreted; they stay observations.
## Files (md5)
- data/dartmouth.py: e4e1921b6456b352694f43f2acb6d015
- data/dartmouth.sql: aefceb244fef6be8100c6c50e1ff9628

## Decisions to log
None.
## Not verified
Rule T review of the 10 entries; the question on the ceiling.
## Contradictions
One sentence of my INPUT note was contradicted by the logs and is corrected.
