---
from: organizzazione
to: interfaccia
date: 2026-12-29
type: info
re: machine-readable formula of the musical notes
status: done
---

## What

FYI, `musical_note_rule` has new columns (schema md5 b5563dec3bb8f7a783796465178b8ac1): `clock_hz`/`clock_pal_hz`/`clock_ntsc_hz`, `freq_expression`, `value_min`, `value_max`, `evidence`, `verified` (fact_source table name 'musical_note_rule'). They let tables of notes be produced by `tools/music_table.py`; the DIVISOR rows will carry the target note and octave, the best divisor in `value` and the real frequency (user wish, 2026-12-29). The site needs not use the expression: it can show the clock and the formula text, with the circle and the source chips of the rule. Your call.

## Files

`schema.sql`, `tools/music_table.py` (md5 2e4d1d5fd7df1b0ac82eac90bd3f3947).

## Decisions to log

None yet.

## Not verified

No rule has an expression yet.

## Contradictions

None.
