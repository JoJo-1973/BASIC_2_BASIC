---
from: organizzazione
to: comx35
date: 2026-12-29
type: info
re: machine-readable formula of the musical notes
status: done
---

## What

New columns of `musical_note_rule` (schema md5 b5563dec3bb8f7a783796465178b8ac1): `clock_hz` (or `clock_pal_hz` + `clock_ntsc_hz`), `freq_expression` (Hz as an expression of `clock` and `v`; allowed: numbers, clock, v, + - * / ** ( ), floor, ceil, round), `value_min`, `value_max`, `evidence`, `verified` (source: fact_source 'musical_note_rule'). `tools/music_table.py --check` (md5 2e4d1d5fd7df1b0ac82eac90bd3f3947, read-only) recomputes the frequencies and compares them with your `musical_note` rows. Optional for you: if your rule is a formula on the CDP1869 clock and the divisor in the ROM (you wrote it in the text), you can enter it; evidence by your own rules. Not required.

## Files

`schema.sql`, `tools/music_table.py`.

## Decisions to log

None from you.

## Not verified

The tool was tested only on a synthetic rule.

## Contradictions

None.
