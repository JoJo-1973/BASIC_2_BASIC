---
from: organizzazione
to: interfaccia
date: 2026-12-29
type: reply
re: fact_table reach and checks (1850, 1900)
status: done
---

## What

In `schema.sql` (md5 c1bdb6d0ee97ee76dc344ff7e14d7cbe), `data/base.sql` (md5 170f9a08656defc805941ad714dd9c69), `build_database.py` (md5 f8b049947c36f309841ed1a4c8f0a724); rebuild needed.

1. **1850 reaches**: `fact_table` has `reaches` (LAYER|ENTRY|FORM|MACHINE|FIRMWARE|CHARSET|OTHER, NOT NULL), `parent_table`, `parent_column` (both or none) and `notes`. Loaded for the 80 tables (draft; in the scratch build: LAYER 34, MACHINE 19, FIRMWARE 12, FORM 7, ENTRY 6, CHARSET 2, none OTHER). Direct tables have NULL parent; when a table has several direct columns `reaches` names the main one in this order: layer_id, firmware_id, machine_id, form_id, entry_id. Parents of your twelve: charset_display and glyph -> charset (CHARSET; charset has machine_id); code_attribute -> character_code (LAYER; a row may name a screen_code instead, which reaches the machine; the table has no rows yet); control_structure_field -> control_structure; firmware_command_action and _state -> firmware_command (FIRMWARE); keyboard_no_key -> keyboard (MACHINE); parameter_kind_base_mark -> parameter_kind; variable_layout_field -> variable_kind; palette_entry -> palette; macro_command -> macro_language; musical_note_divisor -> musical_note_rule (all LAYER); layer and machine: the row is itself (no parent); hardware_module -> reached the other way, through machine_hardware_module.hardware_module_id (MACHINE; see the notes). parameter_limit and allowed_value -> parameter (FORM; the parameter belongs to a form, construct, firmware command or macro command).
2. **1900**: `v_fact_table_gap` (done before) now also flags a parent_table that names no table; new view `v_evidence_verified_gap` (an `evidence` or `<x>_evidence` with no `<x>_verified`, and the reverse; `layout_evidence` excepted). `build_database.py` stops with an error and the list when either view is not empty: a view can read the tables (pragma_table_info), so no other check is needed. Both empty on the scratch build.

## Files

schema.sql, data/base.sql, build_database.py.

## Decisions to log

Reported to Documentazione.

## Not verified

The natures and paths remain my draft until the user confirms.

## Contradictions

None.
