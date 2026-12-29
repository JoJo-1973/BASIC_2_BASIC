---
owner: chat "Organizzazione del database"
scope: table fact_source, the single place for the source of a row, its keys, views and the transition from the old source columns
status: draft
last_review: 2026-12-27
cap: 15 KB
---

# The source of a row: `fact_source` (user decision 2026-12-27)

A free text carries a reference only as `[N] locator` (`schema/source-references.md`); the source of a row is recorded in `fact_source`, the one place for it (table_name, row_id or row_key, source_id, page, location, notes). One row = one source of one row; several per row. Every table with an `evidence` column can have rows (closed list in `schema.sql`); the lineage tables keep their own `*_source` tables. The row is named by `row_id` (the `id`) or, for the 14 tables with a composite key or a key that is not `id` (form_action, firmware_command_action, firmware_command_state, firmware_error_command, firmware_ignored_code, firmware_input_key, machine_dialect, machine_hardware_module, palette_entry, palette_selector, parameter_kind_base_mark, procedure_action, procedure_step, key_position_evidence), by `row_key` = the key columns in primary-key order joined by `/` (`form_action`: `<form_id>/<action_id>`; `key_position_evidence`: `<machine_id>`); no table gets a new key, so no generator changes. Rule: a row with evidence MANUAL has at least one `fact_source` row; a link row is also covered by a row of its parent (form: syntax_form; command: firmware_command; procedure; palette; firmware; machine; parameter_kind). INFERRED and TESTED rows may have one (a test report is a source of kind test). Checks: `v_fact_source_problem` (dangling pointer, must be empty), `v_fact_source_gap` (MANUAL rows with no source: the work list), `v_page_location_problem` (covers `fact_source`). The build derives the rows from the correct `[N] locator` of the texts (`schema/source-references.md`); the generator writes the row itself only for a fact with no text (key position, glyph, link row); never by the number of a generated id (D-0431).

**Old columns (removed 2026-12-28, D-0470).** `source_id`, `page`, `location` of syntax_form, example, editor_row, firmware_command, firmware_access, firmware_language_command, hardware_module, palette, procedure, color_space, device_code, function_call_precedence, key_position_evidence, `source_id` of firmware_command_state, and the table `entry_source` no longer exist: every source is a `fact_source` row (written by the generator, or derived by the build from the `[N] locator` of the texts, `tools/refs.py`). The copy file `zz_fact_source_copy.sql` and the view `v_fact_source_legacy_diff` are gone.

## The register `source`

The chat "Organizzazione del database" keeps the table `source` (user decisions 2026-12-27). `kind` is a closed list: MANUAL, BOOK, MAGAZINE, WEB, IMAGE, LISTING, OTHER (mandatory, NOT NULL since 2026-12-28); a new kind is a decision. Check: `python tools/sources_check.py` (no title, kind NULL, WEB without url, source no row points to). Each system chat writes its own sources in its id block.
