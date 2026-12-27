---
owner: chat "Documentazione"
scope: what a feature is and how it is answered, the examples rule, notes on always-present tables; the catalogue itself is in data/base.sql
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# Features, examples and table notes

## Features

- A **feature** is a question that **every dialect answers**. The catalogue is fixed and kept in `data/base.sql`: `feature_kind` (code, question, typical answers, description, position), grouped in `feature_section` (subsections, so related features stay together).
- The answers are in `feature` (they follow the layers: value, notes, `evidence`, `verified`). `feature_kind.value_mode` is FREE (free text), LIST (a closed list: the CODE goes in `feature.value`, the codes are rows of `feature_value`; detail goes to `notes`) or MULTI (several codes at once in one layer, one row per code, UNIQUE layer + kind + value; NONE and NOT_STATED only alone). Views `v_feature_value_problem` and `v_feature_multi_problem` must be empty (D-0432, D-0438, D-0439). An answer Claude is not sure of is entered with `verified` = 0 ("to verify"), never invented.
- The view `v_dialect_feature_all` returns every dialect x every kind, with `feature_id` NULL when the answer is missing; the site shows missing answers as "not entered".
- Facts already in other tables are not repeated: the numeric range is in the data types, the error report format is in the notes of the error table.
- The catalogue (sections, kinds, questions, typical answers, descriptions) is defined only in `data/base.sql` (`feature_section`, `feature_kind`); this document does not copy it. The rules that show a feature in the notes of an entry are in the same file (`feature_note_rule`).
- Counts of features written in the dossiers (e.g. "13 features" for ZX80 and FX-700P on 2026-11-22) are out of date: the catalogue has grown since.

### Answers of STRING_STORAGE and ARRAY_BASE

The answers per dialect live in the system dossiers, not here.

## Examples

- **Every entry of every dialect must have at least one usage example**, from the start of the dialect: the generator of the dialect writes them; they are not created automatically and are not optional.
- Each entry has one or more examples (`example`): title, description, example code and expected result (what appears on screen, or what happens), optionally tied to a form, a machine and a source.
- `example.evidence` (MANUAL, TESTED, INFERRED; no NULL is left, D-0419) says how the `expected_result` is known: MANUAL if the example is printed in a source (source and page kept), TESTED if run on the machine or an accepted emulator, INFERRED if deduced (D-0420).
- **Examples written by Claude are always flagged to verify** (`verified` = 0). Only the editor sets `verified` = 1, after trying them (e.g. on an emulator).
- The site shows a "to verify" tag; the dialect page counts the entries with examples and the examples still to verify.

## Notes on tables

- Every always-present table has notes for the whole table (`table_status.notes`, e.g. the ZX80 error format `n/m`, shown above the error list); each row has its own description or notes column.

## See also

- `docs/schema/operators-keywords-notation.md`, `docs/rules/data-generators.md`; per-dialect state in `docs/systems/`.
