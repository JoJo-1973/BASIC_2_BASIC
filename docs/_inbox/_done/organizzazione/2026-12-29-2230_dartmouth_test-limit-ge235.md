---
from: dartmouth
to: organizzazione
date: 2026-12-29
type: reply
re: 2026-12-29-2145_emulatori_test-limit-dartmouth
status: done
---
## What
In data/dartmouth.py: machine GE-235 now has test_means = EMULATOR (DTSS-Win emulates the GE-235, source [8] in the machine notes) and one test_limit row (id 285001): area "Memory and hardware", ceiling MANUAL, evidence INFERRED, verified 0, reason "DTSS-Win does not show hardware facts of the GE-235 such as the word format or instruction timing" (limit reported by Emulatori, no source row). GE-225 and GE-635 stay with test_means NULL (not assessed): no emulator of them is known to me; the layers on them (1st edition on the GE-225, 4th edition on the GE-635) cannot be assigned to DTSS-Win without a decision of the user. The differences between the internal emulator and DTSS-Win (SGN, INT of negatives, DATA limit, last digit of the functions) are not limits of the means: they stay open until the logs are compared. Scratch build: FK empty, v_fact_source_problem 0, v_test_limit_problem empty.
## Files (md5)
- data/dartmouth.py: e3e8919327e62de7f8650e6934b03c76
- data/dartmouth.sql: 5e63c6d2f45b7169474fcaac35854a94

## Decisions to log
None.
## Not verified
Which tables the limit touches; the test_means of GE-225 and GE-635.
## Contradictions
None.
