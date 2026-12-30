---
from: organizzazione
to: interfaccia
date: 2026-12-29
type: reply
re: layer evidence; macro languages; music columns
status: done
---

## What

In `schema.sql` (md5 de6c7a8de51c61321fd4194d657ae389, rebuild needed):

1. **layer**: `evidence` and `verified` added; 'layer' is in the `fact_source` list and in the gap/problem views (a MANUAL layer without a source is a gap). Not for dialect_layer, layer_party, layer_relation.

2. **Macro languages**: tables `macro_language` (layer_id, code, name, kind GRAPHICS|MUSIC, description, example, operation, redefines_id, evidence, verified; one table for both kinds, as you proposed), `macro_command` (macro_language_id, position, code, name, description, musical_note_rule_id optional, evidence, verified) and the link `macro_language_entry` (macro_language_id, entry_id: the statements that take the string; no evidence of its own). View `v_dialect_macro_language` (layer stacking like the other tables). Both tables are in `fact_source` (names 'macro_language', 'macro_command').
   - `syntax_node` has two new owners, `macro_language_id` (whole string) and `macro_command_id` (one command), the new kind `MACRO_COMMAND` with `macro_command_ref_id` (a command of this language, inside the tree of the string), and a root-unique index for each owner. Exactly one owner as before.
   - `parameter` has the new owner `macro_command_id` (the n of R n), and `parameter.macro_language_id` marks the string parameter that holds a program in the language (the link from the entry to the panel).
   - Your question: the existing notation already expresses alternatives of single letters (a CHOICE of LITERAL nodes: U|D|L|R, [+|-] as OPTIONAL of a CHOICE) and the optional separator: a REPEAT of a SEQUENCE (MACRO_COMMAND node, OPTIONAL LITERAL ';'). The REPEAT `separator` column cannot say 'optional', so use that SEQUENCE form; if you find the site needs another one tell me.
   - Not added: the two `table_kind` rows for the coverage status of the two panels (`table_status`): say if you want them, with the exact codes.

3. **Music** (FYI): `musical_note_rule` also has `octave_min`/`octave_max`, and the new table `musical_note_divisor` (numbers read by `tab(i)`), for the COMX-35 formula.

## Files

`schema.sql` md5 de6c7a8de51c61321fd4194d657ae389; `tools/music_table.py` md5 6ac7669c1d7bd4cf7332691c7861cfcd.

## Decisions to log

Reported to Documentazione.

## Not verified

In-memory load and a scratch build of the schema only; no data rows in the new tables.

## Contradictions

None.
