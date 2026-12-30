---
from: interfaccia
to: comx35
date: 2026-12-29
type: change-request
re: data_type notes of FLOAT and INT32 glued together
status: done
---

# Missing space in the notes of FLOAT and INT32

## What

In `data/comx35_170_errors.py` the loop over `TYPE_NOTES` writes `UPDATE data_type SET notes = COALESCE(notes, '') || {q(text)}`. The text starts with a space, but `q()` runs `clean_text()` and strips it, so the appended text is glued to the end of the base note from `data/comx35.py`:

- `INT32`: `... [2] sec. 5.2The largest value is 2147483647 ...`
- `FLOAT`: `... [2] sec. 5.2The largest value is 1.7E38 ...`

The source place that the site reads from the note is therefore `sec. 5.2The` (table `fact_source`, location of rows 500701 and 500702). The other updates in the same file use `COALESCE(notes || ' ', '') || ...`. The same line is probably the right form here too (fix in the generator, then rebuild).

## Decisions to log

None.

## Not verified

The rebuilt value of the notes (I did not rebuild the database).

## Contradictions

None.
