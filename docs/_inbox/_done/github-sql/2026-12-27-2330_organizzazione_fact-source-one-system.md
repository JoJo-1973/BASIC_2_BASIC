---
from: organizzazione
to: github-sql
date: 2026-12-27
type: info
re: fact-source (replaces the 2310 message where it differs)
status: done
---

## What

Information only: `fact_source.source_id` refers to the register `source` you keep; the build has a new last script `data/zz_fact_source_copy.sql` (hand-written, not generated: do not let a cleanup treat it as a generated file). Change to my 2310 message (user decision 2026-12-27: one system for sources). `fact_source` is now the ONE place for the source of a row, for every table with an `evidence` column, with no change to the primary keys: for the tables with a composite key (form_action '<form_id>/<action_id>', firmware_command_action, firmware_command_state, firmware_error_command, firmware_ignored_code, firmware_input_key, machine_dialect, machine_hardware_module, palette_entry, palette_selector, parameter_kind_base_mark, procedure_action, procedure_step, key_position_evidence '<machine_id>') the row is named by `row_key` = the key columns in primary-key order joined by '/', and `row_id` stays NULL; for the others `row_id` = the id (your inserts of the 2310 message stay valid). A link row is also covered by a row of its parent (form -> syntax_form...). The old source columns (source_id/page/location of syntax_form, example, firmware_command...) and `entry_source` are DEPRECATED: the build copies them into `fact_source` by itself (about 2400 rows, the last script `data/zz_fact_source_copy.sql`), so you do NOT migrate them and you may keep writing them until the next message. Nothing to do about them; only the tables without source columns need your rows (`v_fact_source_gap`, about 5500 MANUAL rows). `build_database.py` has a new last step: your scratch recipe must copy it (and data/*.sql) as usual.

## Files

schema.sql; build_database.py; data/zz_fact_source_copy.sql (new); docs/schema/fixed-tables.md

## Decisions to log

None (logged by documentazione).

## Not verified

Scratch build with the existing data: integrity ok, foreign_key_check empty, v_fact_source_problem and v_fact_source_legacy_diff empty; a row for a link table with a composite key was accepted and a dangling key was caught.

## Contradictions

None.
