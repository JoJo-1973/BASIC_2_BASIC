---
owner: chat "Documentazione"
scope: newest decisions (one line each) and the index of the decision files by topic; the older decisions are in docs/decisions/
status: stable
last_review: 2026-12-12
cap: 40 KB (append-only log)
---

# Decision log

Format, one line each, newest at the bottom:

`D-NNNN | YYYY-MM-DD | chat | summary (<= 200 characters) | link or "-"`

Codes are never reused. A superseded decision moves to `docs/archive/DECISIONS_superseded_*.md` with the decision that replaces it. **Newer decisions win**: the ones below are newer than every decision in `docs/decisions/`.

New decisions are appended here. When this file passes 12 KB, Documentazione moves the oldest ones to the topic file they belong to (nothing is dropped).

## Decisions by topic: read the file of your topic besides this one

| File | Topic | Decisions |
|---|---|---|
| `docs/decisions/process.md` | Process: documentation, files, repository, ids and chats | 51 |
| `docs/decisions/schema.md` | Schema and database: tables, vocabularies, glyphs and Unicode | 19 |
| `docs/decisions/schema-entries-and-types.md` | Schema: actions, entries, firmware, types (newer decisions) | 28 |
| `docs/decisions/site-panels.md` | Site: dialect page panels and keys (D-0230 to D-0289) | 20 |
| `docs/decisions/schema-editing-characters.md` | Schema: editing, operators, characters, markets (D-0240 and later) | 23 |
| `docs/decisions/schema-editing-characters-2.md` | Schema: characters, glyphs, keyboards, errors, newer (D-0316 and later) | 23 |
| `docs/decisions/site.md` | Site: design, machine page, style rules | 36 |
| `docs/decisions/site-panels-2.md` | Site: dialect page panels and keys, newer (D-0290 and later) | 31 |
| `docs/decisions/schema-editing-characters-3.md` | Schema: characters, glyphs, Unicode and character sets, newer (D-0358 and later) | 24 |
| `docs/decisions/rights.md` | Rights, licences and third-party material (D-0378 and later) | 8 |
| `docs/decisions/schema-editing-characters-4.md` | Schema: characters, names of codes, ASR-33, newer (D-0398 and later) | 10 |
| `docs/decisions/evidence-and-review.md` | Evidence, verified, Rule T and review of entries (D-0417 and later) | 11 |
| `docs/decisions/site-entry-page.md` | Site: entry page (rules A7 to A22 and later) | 27 |
| `docs/decisions/systems.md` | Systems: decisions and facts of each machine and dialect | 36 |
| `docs/decisions/systems-2.md` | Systems: newer decisions (D-0160 and later) | 32 |
| `docs/decisions/taxonomy.md` | Taxonomy and lineage | 7 |
| `docs/decisions/tests.md` | Tests and verification | 24 |

## Newest decisions






D-0432 | 2026-12-27 | user | the values of the features are closed lists: feature_kind.value_mode (FREE default, LIST), table feature_value(feature_kind_id, code, text), view v_feature_value_problem (must be empty); the CODE goes in feature.value; kind by kind with the owners and the user; pilot TRUTH_TEST (NONZERO, COMPARISON_ONLY) | schema.sql, data/base.sql
D-0433 | 2026-12-27 | user | key_code.modifier stays as printed on the keys (CNTL on the COMX-35, CTRL elsewhere), parts joined by " + ", and is checked against the modifier keys (is_modifier = 1) of the machine by v_key_modifier_problem (must be empty) | schema.sql
D-0434 | 2026-12-27 | user | the states that change the plane of the keys are a closed list per machine: table key_plane_state(machine_id, code, text, notes); key_code.plane_state holds the code; view v_key_plane_state_problem; owners write the rows and migrate their key rows | schema.sql
D-0435 | 2026-12-27 | user | firmware_state: initial_kind (VALUE / NOT_INITIALIZED / NOT_STATED); initial_value only for VALUE, never the words "not stated" or "not initialized"; view v_firmware_state_problem; the site shows NOT_STATED as "to verify" | schema.sql
D-0436 | 2026-12-27 | user | the authors of dialects and layers come from the genealogy parties: dialects from their node (v_dialect_party), layers from layer_party(layer_id, party_id, role, position); dialect.author and layer.author deprecated, removed when the gap views v_dialect_party_gap and v_layer_party_gap are empty | schema.sql
D-0437 | 2026-12-27 | user | the place in a source is split in two columns: page (number as printed, any form, no "p." prefix) and location (new in 16 tables; canonical abbreviations ch., sec., App., Tab., Fig., Pt., Sh., Col., Fn., Ex., Ln., @), checked by v_page_location_problem (must end empty); tool tools/page_split.py; a place the source does not give stays NULL | schema.sql
D-0438 | 2026-12-27 | user | the ten yes/no feature kinds (MULTIPLE_STATEMENTS, FOR_RUNS_ONCE, ...) have the closed list YES / NO / NOT_STATED / NOT_APPLICABLE; features get evidence (MANUAL / TESTED / INFERRED) | schema.sql, data/base.sql
D-0439 | 2026-12-27 | user | closed lists approved for the other feature kinds (group C: LET, STATEMENT_SEPARATOR, NEXT_VARIABLE, ... 16 kinds); INTEGER_CONVERSION is what happens to a floating-point value given to an integer parameter, not whether the dialect has INT, FIX, CINT or ROUND; value_mode MULTI (one row per code, UNIQUE layer + kind + value; v_feature_multi_problem) for TYPE_DECLARATION and MODAL_KEYBOARD | data/base.sql, schema.sql
D-0440 | 2026-12-27 | user | evidence column on 22 more tables (entry_error, error_rule, parameter_kind, data_type, variable_kind, form_action, procedure_step, firmware, firmware_state, musical_note, palette_entry, glyph, machine, machine_hardware_module and others); TESTED follows Rule T and, for tables without entry_review, only when the test covered that very row; verified stays 0 | schema.sql
D-0442 | 2026-12-27 | user | rules for adding a dialect and for coverage: every row written has a source read and an evidence (never NULL, only the tables that apply, no references to generated ids); coverage is completeness, raising evidence to TESTED (Rule T) is a separate goal | docs/rules/extraction-checklist.md
D-0443 | 2026-12-27 | user | MIXED_NUMERIC_MODES gets the code AUTOMATIC (automatic conversion between numeric types; the codes are AUTOMATIC, ERROR, NOT_APPLICABLE, NOT_STATED); NOT_APPLICABLE means one numeric type only | data/base.sql
D-0444 | 2026-12-27 | Tassonomia | dialect party gap (`v_dialect_party_gap`) lists the dialects with no party at all, not those with no DEVELOPER: a producer alone is enough (for COMX only the producer is known) | [schema.sql](../schema.sql)
D-0445 | 2026-12-27 | Organizzazione | build_database.py runs the part of a data script after the line `-- AFTER_LINEAGE` after data/lineage.sql (layer_party reads party, filled by lineage.sql); one marker per file at most | [data-generators](rules/data-generators.md)
D-0446 | 2026-12-27 | user | how a BASIC program reads a key: several ways per key from a closed list per machine (`key_read_method`, `key_code_read`; `key_code.read_with` deprecated, to remove after migration); checks `v_key_read_gap`, `v_key_read_problem` | [character-model](schema/character-model.md)
D-0447 | 2026-12-27 | user | glyph.evidence is MANUAL only for a ROM dump with md5; a bitmap read from an image (Apple-1 datasheet, FX-700P web page) is INFERRED | [character-model](schema/character-model.md)
D-0448 | 2026-12-27 | user | `.claude/` (private slash commands of the chats) is local only, ignored by git; nothing under it was ever tracked | [.gitignore](../.gitignore)
D-0449 | 2026-12-27 | user | static facts of a dump (token values, keyword strings, error texts, tables, addresses, codes, bitmaps) are MANUAL when the original dump md5 is in the source, a re-runnable script in tools/<cpu>/ compares it with the database and entry_source gives the addresses; behaviour stays INFERRED until a manual or a test; no tests are designed for static facts | [extraction-checklist](rules/extraction-checklist.md)
D-0450 | 2026-12-27 | GitHub/SQL | chats run only read-only git commands in the device shell (no add/commit/stash/checkout/reset/pull/fetch/gc, no plain status: use `--no-optional-locks`); commits only by the user with GitHub Desktop; a stale `.git/index.lock` of 2026-12-25 blocked GitHub Desktop and was removed with the user permission | [shared-files](rules/shared-files.md)
