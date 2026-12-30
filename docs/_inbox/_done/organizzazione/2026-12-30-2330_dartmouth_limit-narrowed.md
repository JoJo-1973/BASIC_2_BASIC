---
from: dartmouth
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-30-2310_organizzazione_limit-narrow
status: done
---
## What
The area row 285001 of the GE-235 is replaced by three table rows (ids 285001 memory_area, 285002 memory_pointer, 285003 device_code), same reason, ceiling MANUAL, evidence INFERRED. Scratch build: foreign_key_check empty, v_fact_source_problem 0, v_test_limit_problem 0, v_above_ceiling 0, v_above_ceiling_dialect 0 (scratch with the files on disk now).
## Files (md5)
data/dartmouth.py 62556683334bf0b55799b13c5e2a3ed2
data/dartmouth.sql 47668f66b6118af62353cf570b6f5ae0
## Decisions to log
2026-12-30 dartmouth: the test limit of the GE-235 is by table (memory_area, memory_pointer, device_code), not by area.
## Not verified
Nothing sets verified.
## Contradictions
None.
