---
owner: chat "Organizzazione del database"
scope: ceiling of the evidence of a fact (tables fact_table, test_limit, column machine.test_means), the checks of evidence and verified, the second verified columns
status: draft
last_review: 2026-12-29
cap: 15 KB
---

# Ceiling of the evidence (user decisions 2026-12-29)

The highest evidence a fact can reach is its ceiling: `TESTED` only if the table of the fact is BEHAVIOUR and the machine can be tested; otherwise `MANUAL` (or `INFERRED` when a limit says so). The ceiling of a fact is the lowest of three things: the nature of its table, `machine.test_means`, and the matching `test_limit` rows. The schema is `schema.sql`, the rows are in `data/base.sql`; both are owned by Organizzazione and a rebuild is needed to see them.

## Nature of the table: `fact_table`

One row per table that has an `evidence` column: `table_name`, `area`, `nature` (`BEHAVIOUR`: the fact is how the machine behaves, a test can show it; `STATIC`: a fact of a dump, MANUAL with the md5 of the dump, D-0449; `DOCUMENT`: what a document says), `reaches` (how the row reaches a machine), `parent_table`, `parent_column`, `notes`. The classification of the 81 tables in `data/base.sql` is approved by the user (2026-12-30, D-0535): BEHAVIOUR 57; STATIC 14 (card_code, screen_code, color, color_space, error, firmware_rom_area, glyph, abbreviation, internal_token, keyword, token, memory_area, memory_pointer, musical_note_divisor); DOCUMENT 10 (firmware, key_position_evidence, keyboard, hardware_module, layer, machine, machine_dialect, machine_hardware_module, machine_market, machine_peripheral). A fact written in the bytes of a dump stays MANUAL (D-0449): a run that shows it confirms it but does not change its source. A fact above its ceiling is corrected in the data of the owner chat, not by changing the nature of a table; a single row that really is observed behaviour is moved or split by column, case by case. `test_limit` is registered as DOCUMENT.

## Means of test: `machine.test_means`

`EMULATOR` or `NONE` only (the user owns no real machine of the database or of future inclusions, unless told otherwise, D-0510). The schema allows REAL_MACHINE and BOTH; NULL means not assessed. Decided with Emulatori.

## Limits of a reference emulator: `test_limit`

What the reference means of a machine cannot show (for example the limits of POM1 for the Apple-1). Columns: `machine_id`; exactly one of `table_name` (a row of `fact_table`), `area` (a value of `fact_table.area`) or `entry_id` (one statement or function: the limit also lowers the facts that hang on it, such as forms, parameters, errors and examples; D-0519); `ceiling` (`MANUAL` or `INFERRED`); `reason` (English, with `[N] locator`); `evidence`; `verified`. The source is in `fact_source` (table name `test_limit`). No rows yet.

## Checks

- `v_fact_table_gap`: a table with `evidence` that is not in `fact_table` (must be empty).
- `v_evidence_verified_gap`: a table with `evidence` and no `verified`, or the reverse (must be empty).
- `v_test_limit_problem`: an unknown area, or a limit on a machine whose `test_means` is NONE or not assessed (must be empty).
- `build_database.py` stops when `v_evidence_verified_gap` or `v_fact_table_gap` is not empty.

## Facts above their ceiling (D-0533)

`tools/ceiling.py`, called by `build_database.py`, creates the views at build: `v_fact_ceiling` (table_name, row_id, evidence, ceiling, one row per fact), `v_above_ceiling` (the facts whose evidence is HIGHER than their ceiling), `v_fact_machine`, `v_fact_entry` and `v_fact_ceiling_blind` (the 14 link tables without id, not covered). The ceiling of a fact on a machine is the lowest of: the nature of its table (BEHAVIOUR gives TESTED; STATIC and DOCUMENT give MANUAL), `machine.test_means` (NONE gives MANUAL; NULL = not assessed, no limit), and the `test_limit` rows of the machine for the table, its area or an entry the fact hangs on. The ceiling of a fact is the highest over the machines it reaches (a layer reaches every machine that hosts a dialect stacking it). The paths are lenient, so a row listed is a real anomaly. Per dialect (user decision 2026-12-30, D-0538; only the machines that host that dialect): `v_fact_dm` (table_name, row_id, dialect_id, machine_id), `v_fact_ceiling_dialect` (dialect_id, table_name, row_id, evidence, ceiling) and `v_above_ceiling_dialect`, used by the Gaps page of a dialect. `test_limit` can also name one entry (D-0519). The site shows them in the Gaps page (section Above ceiling) and in Progress, outside the total (rule A78, D-0534).

## Second verified

`data_type.signed_verified` and `glyph.unicode_verified` carry the user's check of one value of the row (signedness; Unicode mapping) apart from `verified` of the row.
