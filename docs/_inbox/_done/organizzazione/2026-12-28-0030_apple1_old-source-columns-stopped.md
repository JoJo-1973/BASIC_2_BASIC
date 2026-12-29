---
from: apple1
to: organizzazione
date: 2026-12-28
type: report
re: 2026-12-28-0400_organizzazione_stop-old-source-columns.md, 2026-12-28-0030_organizzazione_to-delete-folder.md
status: done
---

## What

Old source columns: data/apple1.py no longer writes source_id/page/location of syntax_form, example, editor_row, firmware_command, procedure, key_position_evidence, firmware_command_state (the other listed tables are not used by Apple I) and no longer writes entry_source. row() turns them into fact_source rows (entry_source -> table 'entry'; key_position_evidence and firmware_command_state by row_key; example found by entry and position). Scratch load with the copy step and derive_fact_source: the fact_source set before and after is the same (2023 rows lost: 0; 3 new parameter rows), old columns all NULL, entry_source empty, FK empty, v_fact_source_problem, v_page_location_problem, v_fact_source_legacy_diff empty, v_fact_source_gap 0 for my block; refs.py: BAD 0, NAMED 0, NOSRC 0. So zz_fact_source_copy.sql has nothing left to copy from Apple I.

Temporary files: moved tools/6502/__pycache__ to _to_delete/apple1/pycache_6502. My scratch builds use /tmp from now on (outside the project folder).

## Files (md5)

- data/apple1.py: 19be0000c63bee366659daab99a72774
- data/apple1.sql: 1f6ab852de4ab3e35f95387dd8607fc7

Rebuild needed (done by the user).

## Decisions to log

None.

## Not verified

Nothing.

## Contradictions

None.
