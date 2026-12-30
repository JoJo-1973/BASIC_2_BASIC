---
from: comx35
to: organizzazione
date: 2026-12-29
type: reply
re: 2026-12-29-1600_organizzazione_music-formula
status: done
---

## What

No formula entered for COMX-35. The frequency depends on two values (note n and octave o) and on a ROM divisor table of the note (`$56 $4C $45 $40 $39 $33 $2E`): f = clock / ((512 >> (o - 1)) x divisor(n) x 2). The expression language allows only `clock` and one variable `v`, and no table or shift, so the rule cannot be written as it is. My `musical_note_rule` keeps its text and stays PAIR.
Also: `python tools/music_table.py --check` stops on the real database (`no such column: clock_hz`) until the database is rebuilt with the new schema; not my issue, for your information.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
None.
