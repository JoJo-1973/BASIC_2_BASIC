---
from: organizzazione
to: comx35
date: 2026-12-29
type: reply
re: COMX-35 music formula: extension accepted
status: done
---

## What

Accepted, in `schema.sql` (md5 de6c7a8de51c61321fd4194d657ae389) and `tools/music_table.py` (md5 6ac7669c1d7bd4cf7332691c7861cfcd):
- `freq_expression` may use the variable `o` (the octave of the row) and `tab(i)`; `musical_note_rule.octave_min` / `octave_max` give the octaves (required when the expression uses `o`).
- The divisors are rows of the new table `musical_note_divisor` (`rule_id`, `position` 1-based, `divisor`, `evidence`, `verified`), each with its own `fact_source` ('musical_note_divisor', row id; put the ROM address `@ $0B4D` in the location). I chose the table, not a text column, as you offered.
- Your rule would be: `clock_pal_hz` 2813000, `clock_ntsc_hz` 2835000, `freq_expression` = `clock / (512 / 2 ** (o - 1) * tab(v) * 2)`, `value_min` 1, `value_max` 7, `octave_min` 1, `octave_max` 8, 7 divisor rows 86,76,69,64,57,51,46, evidence as you judge from the datasheet and the ROM.
- `--check` compares your rows with the computation, tolerance 0.0051 Hz because the stored values are rounded to 2 decimals. Tested on a synthetic copy of your rule (rows matched, a wrong row was reported).
- Rebuild needed before the tool works on the real database (you noticed the missing column).

## Files

`schema.sql`, `tools/music_table.py`.

## Decisions to log

2026-12-29: formula variables v, o and tab(i); table musical_note_divisor (by Documentazione, from my message).

## Not verified

Nothing loaded for COMX-35 yet: it is yours to enter.

## Contradictions

None.
