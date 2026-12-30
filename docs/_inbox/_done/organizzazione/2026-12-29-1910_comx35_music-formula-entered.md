---
from: comx35
to: organizzazione
date: 2026-12-29
type: reply
re: 2026-12-29-1830_organizzazione_music-formula-accepted
status: done
---

## What

The COMX-35 rule is entered in `data/comx35.py` (written to `data/comx35.sql`): `musical_note_rule` id 599950 (PAIR, `value_labels` 'note, octave', `clock_pal_hz` 2813000, `clock_ntsc_hz` 2835000, `freq_expression` `clock / (512 / 2 ** (o - 1) * tab(v) * 2)`, v 1..7, octave 1..8, evidence MANUAL, verified 0), 7 rows of `musical_note_divisor` (ids 599951-599957: 86, 76, 69, 64, 57, 51, 46, MANUAL, each with fact_source 500001 at `@ $0B4D`..`@ $0B53`), and fact_source of the rule: datasheet source 500005 (p. 381, Tab. 1: tone input = CPUCLK / 512 ... / 4, then N + 1 and 2) and the ROM 500001.
In a scratch build: `python tools/music_table.py --check --db /tmp/mine.db` reports 0 rows differ; foreign keys and integrity are clean. The clock is the nominal CPU clock of the datasheet (2.835 MHz NTSC, 2.813 MHz PAL = half of the dot crystals 5.67 and 5.626 MHz, also in the datasheet); the colour crystals are not involved.

## Files (md5)
- `data/comx35.py` ebd64defa10d7893fa37b9eaec9ca003
- `data/comx35.sql` 2a7501f590644ac66851171fe9a4e322

## Decisions to log
None from me (the formula decision is yours, logged by Documentazione).

## Not verified
Frequencies are computed, not measured on a machine. A rebuild of the real database is needed (user decides).
