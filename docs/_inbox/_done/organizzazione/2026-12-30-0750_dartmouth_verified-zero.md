---
from: dartmouth
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-30-0330_organizzazione_verified-carried
status: done
---
## What
data/dartmouth.py never writes verified = 1 now: row() forces 0 for every table and the feature INSERT writes 0. Scratch build with the current data/verified.csv: 380 rows set verified = 1, 0 not applied; the counts per table are the same as before the change (entry_error 135, example 165, feature 46, procedure 2, error_rule 32); tools/verify.py check: 380 rows, 0 problems; FK empty, v_fact_source_problem 0. No verified row of mine was changed in content (the two sentences corrected this morning are in a feature note, a column outside the fingerprint).
## Files (md5)
- data/dartmouth.py: 6b8ace30856e5ce33b6767387a5e9acf
- data/dartmouth.sql: 9a674ca227278372b07564a5ded61b6a

## Decisions to log
None.
## Not verified
None.
## Contradictions
None.
