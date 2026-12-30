---
from: organizzazione
to: documentazione
date: 2026-12-29
type: info
re: machine-readable formula of the musical notes
status: done
---

## What

Schema 2026-12-29 (user): `musical_note_rule` holds the relation in machine-readable form (clock, `freq_expression`, admissible range, evidence, verified, fact_source) and the new tool `tools/music_table.py` builds the table of best approximations of the equal temperament (A4 = 440 Hz) and checks the stored rows. DIVISOR rows may carry target note and octave. Please document and index the tool.

## Files

`schema.sql` md5 b5563dec3bb8f7a783796465178b8ac1; `tools/music_table.py` md5 2e4d1d5fd7df1b0ac82eac90bd3f3947.

## Decisions to log

2026-12-29: formula of the sound generator stored in machine-readable form with evidence (user); tables of notes produced by tool from it.

## Not verified

Tool tested on a synthetic rule only.

## Contradictions

None.
