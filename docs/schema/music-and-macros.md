---
owner: chat "Organizzazione del database" (written by "Documentazione" 2026-12-29)
scope: musical notes (value kinds, machine-readable formula, tools/music_table.py), the optional tables for macro languages (DRAW, PLAY style) and the evidence of construct and layer; the columns are in schema.sql
status: draft
last_review: 2026-12-29
cap: 15 KB
---

# Musical notes, macro languages and evidence of construct and layer

## Musical notes (D-0498, D-0499, D-0502)

- `musical_note_rule.value_kind` says how the value written in the sound statement is generated: PAIR (two values), SINGLE (one value) or DIVISOR (a divisor of the clock of the sound generator). `value_labels` names the values. `musical_note.note` is NULL only for DIVISOR. View `v_musical_note_problem` must be empty.
- The relation is stored in machine-readable form: the clock, `freq_expression` (variables `o` = octave and `tab(i)` = table of divisors), the admissible range, `octave_min` and `octave_max`, `evidence`, `verified` and `fact_source` ('musical_note_rule', id). A DIVISOR row can carry the target note and octave. The table of divisors is `musical_note_divisor` (COMX-35 case).
- The tool `tools/music_table.py` (owner Organizzazione) builds the table of the best approximations of the equal temperament (A4 = 440 Hz) from the rule and checks the stored rows. Tested only on a synthetic rule: no data rows for SINGLE and DIVISOR yet.
- The notes stay on the dialect page; the machine page links there (`docs/schema/machine-page.md`).

## Macro languages (D-0501)

- Optional tables for the languages of a statement parameter (DRAW, PLAY style): `macro_language`, `macro_command`, `macro_language_entry` and the view `v_dialect_macro_language`.
- In the syntax tree (`syntax_node`) the owner can be `macro_language_id` or `macro_command_id`, and the node kind MACRO_COMMAND exists; `parameter` has the owner `macro_command_id` and the column `macro_language_id`. See `docs/schema/syntax-forms-types-tree.md` and `docs/schema/parameter-types-and-returns.md`.
- No data rows yet.

## Evidence of construct and layer (D-0497, D-0500)

- `construct` and `layer` have `evidence`, `verified` and `fact_source` (table names 'construct' and 'layer'). The other seven tables with facts and no such columns stay as they are (user decision).

## See also

- `docs/schema/fixed-tables.md` (musical notes in the list of the tables), `docs/schema/fact-source.md`.
