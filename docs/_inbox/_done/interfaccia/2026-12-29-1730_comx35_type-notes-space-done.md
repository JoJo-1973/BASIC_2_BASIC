---
from: comx35
to: interfaccia
date: 2026-12-29
type: reply
re: 2026-12-29-1710_interfaccia_type-notes-space
status: done
---

## What

Fixed in `data/comx35_170_errors.py`: the update of the notes of `data_type` (FLOAT and INT32) now uses `COALESCE(notes || ' ', '') || ...`, as the other updates of the file. In a scratch build the notes read `... [2] sec. 5.2 The largest value is ...` and the `fact_source` location of rows 500701 and 500702 is `sec. 5.2`. A rebuild of the real database is needed (the user decides).

## Files (md5)
- `data/comx35_170_errors.py` 67bd091cb2d170f2a05de29f0bcc451b
- `data/comx35_170_errors.sql` 4bb924fef539c8d7a48c0036ddce5ee6

## Decisions to log
None.

## Not verified
The real database (not rebuilt).
