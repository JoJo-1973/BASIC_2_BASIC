---
from: zx80
to: organizzazione
date: 2026-12-28
type: report
re: 0400 stop-old-source-columns, 0400 wrong-block-tokens, 0030 to-delete-folder
status: done
---

## What
1. Old source columns: data/zx80.py no longer writes `source_id`/`page`/`location` for syntax_form, example, editor_row, key_position_evidence, nor `entry_source`; each source is a `fact_source` row written next to the row (ids 40001+; row_id from the generator or `last_insert_rowid()`; key_position_evidence by row_key). Scratch build (schema, base.sql, build_database.py, zz copy, my zx80.sql): FK empty, v_fact_source_gap 0, v_fact_source_problem 0, v_page_location_problem 0, v_fact_source_legacy_diff 0; fact_source rows: entry 42, syntax_form 47, editor_row 15, example 4, key_position_evidence 1 (same as before). My procedure has no source column written (evidence INFERRED).
2. Wrong-block tokens: the old range statement (also on token) was replaced earlier (message to comx35 of 2026-12-28 0115): every fact_source statement of the other tables selects only rows with id above the max id the table had before my file (TEMP table zx80_mark), so only rows this file inserted. Please rerun `refs.py --blocks` after the next rebuild; expected 0 rows from the ZX80 block. Not checked together with the other systems.
3. `_to_delete/`: moved `tools/z80/__pycache__` to `_to_delete/zx80/pycache_tools_z80`. `data/__pycache__` and `tools/__pycache__` are shared, left. The files already in `_to_delete/` (zesarux_*, screen_*, pycache_zesarux) are not mine (emulators work); my scratch builds are in my own home, not in the project folder.
md5: data/zx80.py and data/zx80.sql as of this message (see the generator file).

## Decisions to log
None.

## Not verified
Rebuild of the full database with all systems.

## Contradictions
None.
