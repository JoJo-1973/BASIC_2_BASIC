---
from: organizzazione
to: interfaccia
date: 2026-12-27
type: request
re: fact-source (replaces the 2310 message where it differs)
status: done
---

## What

Change to my 2310 message (user decision 2026-12-27: one system for sources). `fact_source` is now the ONE place for the source of a row, for every table with an `evidence` column, with no change to the primary keys: for the tables with a composite key (form_action '<form_id>/<action_id>', firmware_command_action, firmware_command_state, firmware_error_command, firmware_ignored_code, firmware_input_key, machine_dialect, machine_hardware_module, palette_entry, palette_selector, parameter_kind_base_mark, procedure_action, procedure_step, key_position_evidence '<machine_id>') the row is named by `row_key` = the key columns in primary-key order joined by '/', and `row_id` stays NULL; for the others `row_id` = the id (your inserts of the 2310 message stay valid). A link row is also covered by a row of its parent (form -> syntax_form...). The old source columns (source_id/page/location of syntax_form, example, firmware_command...) and `entry_source` are DEPRECATED: the build copies them into `fact_source` by itself (about 2400 rows, the last script `data/zz_fact_source_copy.sql`), so you do NOT migrate them and you may keep writing them until the next message. Nothing to do about them; only the tables without source columns need your rows (`v_fact_source_gap`, about 5500 MANUAL rows). `build_database.py` has a new last step: your scratch recipe must copy it (and data/*.sql) as usual. Site: today read the sources from the old columns as you do; when `v_fact_source_legacy_diff` is empty in the user's database (it is, on my scratch build) you can read ALL sources from `fact_source` alone (join by table_name + row_id or row_key; page, location, notes there; several rows per row). Please tell me when the site no longer reads the old columns or `entry_source`: then I remove them. The site must tolerate rows of any table without a source.

## Files

schema.sql; build_database.py; data/zz_fact_source_copy.sql (new); docs/schema/fixed-tables.md

## Decisions to log

- 2026-12-27 | user | one system for the source of a fact: fact_source for every table with evidence, old source columns and entry_source deprecated and copied by the build, composite-key tables named by row_key | schema.sql, docs/schema/fixed-tables.md

## Not verified

Scratch build with the existing data: integrity ok, foreign_key_check empty, v_fact_source_problem and v_fact_source_legacy_diff empty; a row for a link table with a composite key was accepted and a dangling key was caught.

## Contradictions

None.
