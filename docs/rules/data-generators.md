---
owner: chat "Documentazione"
scope: how the data of the dialects is written and turned into the database (Python sources, SQL scripts, source of truth, tables read from a ROM); not the id blocks, not the schema
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Data generators and the source of truth

## Data files

- Data is written as **Python sources in `data/`**, one file per dialect, that generate the SQL scripts (`data/<dialect>.sql`).
- Syntax trees are described with a small language (`S`, `C`, `O`, `R`, `K`, `L`, `P`) instead of node by node; `P("name", "NUM_EXPR")` gives the parameter type.
- The test data is not in the database: it stays in `test_data.sql` to test the schema.

## Source of truth

- `build_database.py` rebuilds the database from the scripts. It reads `data/*.sql`, **not** `data/*.py`: after editing a data source, run it (or `rebuild_all.py`), or the change does not reach the database.
- Changes made directly in Letos must be copied into `data/` before running it again, or they are lost.
- Structural changes are made in `schema.sql`, never by hand in Letos (see `docs/rules/project-rules.md`).

## Generators that are not dialects

- Block structures are written by each dialect generator in its own block (tables `block_structure`, `block_structure_part`; `docs/schema/control-structures.md`); the transitional converter was removed on 2026-12-13.
- `data/lineage.py` (owner Tassonomia) loads the lineage after the dialects.
- `data/asr33.py` is shared data, not a dialect: the Teletype Model 33 ASR terminal (hardware module, firmware, the 128 character codes and the keyboard drawing with its evidence). Owner chat Dartmouth, id block 290000-299999; `build_database.py` loads it BEFORE the other data files because `data/dartmouth.py` and `data/altair.py` refer to its ids (module 290001). Run `python data/asr33.py` to write `data/asr33.sql`.

## Tables read from a ROM

- A table read from a ROM to generate data is kept in `data/sources/<system>/` as a CSV, with the analysis notes next to it (example: `COMX_SB_usb_command_table.csv`).
- Commands reached only by a token of their own (the 112 USB statements of the Superboard) are `firmware_command` rows without `firmware_access`.
- `firmware.kind` = `CARD_ROM` for every card ROM.

## Character codes run as controls

- A code shown in the manual as a graphic symbol but run by the ROM as a control (COMX-35: codes 10 and 13, `CONTROL` as LF and CR, ROM comparison at `$0258`): `character_code.kind` follows the ROM, not the symbol.
- To check in the other dialects (open).

## Dialect families

- `COMX35_BASIC_V100_EXPBOX` = core (REQUIRED) + box layer (REQUIRED) + DOS, PRINTER, 80COL (OPTIONAL); `layer_relation` REQUIRES towards the box and `layer.hardware_module_id` towards the card. Cards are not dialects. Details: `docs/schema/hardware-modules.md`.

## Every row has a source and an evidence

Every row a generator writes carries its source (read, with `page` and `location`) and its `evidence` (MANUAL, TESTED or INFERRED, never NULL where the table has the column); no generator refers to a row by a generated id (`docs/rules/id-blocks.md`). Rules for a new dialect: `docs/rules/extraction-checklist.md`.

## Rows that read the genealogy: `-- AFTER_LINEAGE`

`party` is filled only by `data/lineage.sql`, which is loaded last. A data script whose statements read `party` (`layer_party`: `INSERT ... SELECT ... FROM party`) writes them at the END of the generated .sql, after one line `-- AFTER_LINEAGE`; `build_database.py` runs what follows that line after `data/lineage.sql`. At most one marker per file (the build stops otherwise); only rows that read `party` go after it. Check: `v_layer_party_gap` has no row of the layers of the dialect after the rebuild (D-0445).

## Sources of a row: `fact_source` and references in free texts (D-0460..D-0463)

- The source of a row is recorded in `fact_source` (table_name, `row_id` = the id, or `row_key` = the key columns joined by `/` for tables with a composite key; source, page, location, notes; several per row) for EVERY table with an `evidence` column. A MANUAL row needs at least one source (`v_fact_source_gap`); write the `fact_source` row at the point where the row is written. The old source columns and `entry_source` are removed (D-0470): write the source only in `fact_source`. Rules: `docs/schema/fact-source.md`.
- A free text (notes, description) does not say "verified", "tested", "inferred" and names no source or section in words. A reference in a text is the callout `[N]` plus a locator from closed lists, after the full stop (`text. [3] pp. 52-53; sec. 4.2; Fig. 7`; grammar in `docs/schema/source-references.md`). The build turns every correct `[N] locator` of a free text of an `id` table into a `fact_source` row (INSERT OR IGNORE): the owner writes only the text. A fact with no text to carry the reference (key positions, glyphs, tables of codes) needs its own `fact_source` row from the generator. Check: `python tools/refs.py`.

## See also

- `docs/rules/id-blocks.md`, `docs/rules/files.md`, `docs/schema/features-and-examples.md`, `docs/schema/operators-keywords-notation.md`.

## New rows in a generator with verified rows (D-0541)

A row verified by the user is recorded in `data/verified.csv`, keyed by its id and a fingerprint of its content (D-0528, D-0532). In a generator that has verified rows, a new row of a table with automatic ids is written AFTER the existing rows: otherwise the ids of the verified rows shift and their verification becomes stale (case Apple I, 2026-12-30: 19 `entry_error` rows). Explicit ids are better where possible. The fingerprint protects: a shifted row is reported NOT APPLIED, never verified by mistake.
