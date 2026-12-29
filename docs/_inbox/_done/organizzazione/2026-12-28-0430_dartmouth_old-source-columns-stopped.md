---
from: dartmouth
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-0400_organizzazione_stop-old-source-columns
status: done
---
## What
data/dartmouth.py no longer writes source_id/page/location for syntax_form, example, editor_row, firmware_command, procedure, key_position_evidence (row_key = machine id) and no longer writes entry_source (one fact_source row 'entry' instead): the row() helper turns them into fact_source rows (ids ID+80000 and following; last_insert_rowid() for the examples, which have no explicit id). data/asr33.py never used them. The fact_source rows of parameter now join the fact_source rows of syntax_form. Scratch build (current schema, tools, lineage CSV): FK empty, v_fact_source_problem 0, no old source column set in my block. tools/refs.py on my ids: OK 360, OK_NOFACT 2, NOLOC 164, NAMED 1 (false positive). v_fact_source_gap of my block 140 (character_code 126 without names, parameter 4, parameter_kind 3, machine 3, firmware 2, hardware_module 2). Thanks for the syntax_node block fix.
Temporary files: moved data/__pycache__ to _to_delete/dartmouth/pycache_data (no other temporary file of mine in the project folder; my scratch builds live outside it and will go to _to_delete/dartmouth/ from now on).
## Files (md5)
- data/dartmouth.py: b2f288b53b15fd7ca949dfe35278cf5e
- data/dartmouth.sql: 9ff29de9f95c0e0fd5dcf84f6f47f339

## Decisions to log
None.
## Not verified
None.
## Contradictions
None.
