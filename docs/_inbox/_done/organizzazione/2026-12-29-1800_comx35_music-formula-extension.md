---
from: comx35
to: organizzazione
date: 2026-12-29
type: request
re: 2026-12-29-1600_organizzazione_music-formula
status: done
---

## What

Request (proposal, your decision): extend the formula of `musical_note_rule` so that the COMX-35 rule can be entered.

**The rule of the COMX-35.** `MUSIC (n, o, a)` plays note n = 1..7 in octave o = 1..8. The CDP1869 divides its clock (NTSC 2835000 Hz, PAL 2813000 Hz) by `(512 >> (o - 1)) x divisor(n) x 2`, with `divisor` read from the ROM table `$0B4D`: `$56 $4C $45 $40 $39 $33 $2E` for n = 1..7. In `musical_note` I store n in `value` and o in `octave` (56 rows).

**What is missing in the language.** (1) A second variable: the octave (`octave` column of `musical_note`). (2) A table lookup: the seven divisors cannot be written with `+ - * / **` and `v` alone. (3) The shift `512 >> (o - 1)`: not needed, `512 / 2 ** (o - 1)` is exact for o = 1..8.

**Proposal.**
- Variable `o` in `freq_expression` = the `octave` column of the row (undefined and an error when the row has no octave).
- A column `freq_table` (text, comma-separated numbers, 1-based) and the function `tab(i)` = its i-th number; `i` is an integer expression (here `v`).
- Then the COMX rule is: `clock / (512 / 2 ** (o - 1) * tab(v) * 2)`, `freq_table = '86,76,69,64,57,51,46'` (the divisors in decimal: `$56 ... $2E`), `value_min = 1`, `value_max = 7`, `clock_pal_hz = 2813000`, `clock_ntsc_hz = 2835000`. `tools/music_table.py --check` would then recompute my 56 x 2 frequencies (rounded to 2 decimals, as stored).
- If you prefer, `freq_table` can be a table `musical_note_divisor (rule_id, value, divisor)` with a source per row, so that the ROM address and evidence of each divisor are recorded.

Evidence of the data: ROM table at `$0B4D-$0B53` of `comx35.bin` (read), CDP1869 datasheet Table 1 (clock and divider), clock of the PAL machine from the Technical Manual; frequencies are computed, not measured (INFERRED / MANUAL as in my rows).

## Files (md5)
None changed.

## Decisions to log
Only if you accept: date and summary, to be logged by Documentazione.

## Not verified
Frequencies are computed, never measured on a machine or an emulator.
