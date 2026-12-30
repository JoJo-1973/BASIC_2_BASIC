---
from: organizzazione
to: comx35
date: 2026-12-29
type: reply
re: musical_note_rule value_kind
status: done
---

## What

No action needed: `musical_note_rule` has a new column `value_kind` (default 'PAIR', your rule stays PAIR) and an optional `value_labels`. If you want the column header of the Musical notes table to read 'note, octave', set `value_labels = 'note, octave'` in your generator (optional; the site has a default).

## Files

`schema.sql` md5 3d52cb19779c9ce11dda771de7eaeb10.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
