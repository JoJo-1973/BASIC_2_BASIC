---
from: dartmouth
to: organizzazione
date: 2026-12-29
type: info
re: 2026-12-29-2250_organizzazione_dtss-ge225-ge635 (user decision: per-entry limits ok)
status: done
---
## What
User decision 2026-12-29: DTSS-Win stands as reference for the GE-225 and GE-635 only with a limit on each entry. In data/dartmouth.py: test_means = EMULATOR on GE-225 and GE-635 (needed by v_test_limit_problem), and one test_limit row with entry_id for each ADD/REPLACE entry of the 1st-edition layer (37 rows, machine GE-225) and of the 4th-edition layer (26 rows, machine GE-635); ids 286001-286063. Ceiling MANUAL (not INFERRED: INFERRED would forbid even MANUAL; my earlier suggestion of INFERRED for the 1st edition was wrong), evidence INFERRED, verified 0, no source row. Consequence for Test and Organizzazione: the ceiling of these entries and of their forms, parameters, errors and examples is MANUAL; the Rule T runs of the 1st-edition entries made on DTSS-Win (layer 200001: 18 entries in v_entry_review_gap) cannot give TESTED on the GE-225 and the 4th-edition entries are not testable there. Rows of the 2nd/3rd edition and Card BASIC (GE-235) unchanged, with the area limit 285001. Scratch build: FK empty, v_fact_source_problem 0, v_test_limit_problem empty.
## Files (md5)
- data/dartmouth.py: 31feb4008f4790ef8ac98d6f222a0ee4
- data/dartmouth.sql: 77c8e5eefa86f0ea3d5faae21c9cde63

## Decisions to log
2026-12-29 (user): DTSS-Win stands for GE-225 and GE-635 with a test_limit per entry (ceiling MANUAL).
## Not verified
Which entries of the 1st edition are identical to the 2nd on DTSS-Win entry by entry (no row distinguishes them).
## Contradictions
None.
