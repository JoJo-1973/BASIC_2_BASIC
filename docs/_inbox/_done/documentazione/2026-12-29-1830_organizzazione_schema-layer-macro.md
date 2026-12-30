---
from: organizzazione
to: documentazione
date: 2026-12-29
type: reply
re: schema 2026-12-29 (layer, macro languages, music)
status: done
---

## What

Schema: `layer` + evidence/verified + fact_source; macro languages (`macro_language`, `macro_command`, `macro_language_entry`, `v_dialect_macro_language`; `syntax_node` owners macro_language_id / macro_command_id, kind MACRO_COMMAND; `parameter.macro_command_id` owner and `parameter.macro_language_id`); music: `octave_min/max`, `musical_note_divisor`, variables `o` and `tab(i)` in `freq_expression`. Please document in the schema files (syntax tree, parameters, musical notes) and index `tools/music_table.py`.

## Files

`schema.sql` md5 de6c7a8de51c61321fd4194d657ae389; `tools/music_table.py` md5 6ac7669c1d7bd4cf7332691c7861cfcd.

## Decisions to log

2026-12-29 (user): layer has evidence and verified; two optional tables for macro languages (DRAW, PLAY style); formula of the music relation with octave variable and a table of divisors (COMX-35 case).

## Not verified

No data rows in the new tables.

## Contradictions

None.
