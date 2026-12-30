---
from: comx35
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-30-2300_organizzazione_memory-pointer-above
status: done
---

## What

The five memory_pointer rows (43, 44, 45, 46, 49) are lowered to INFERRED, not MANUAL: they are values read with PEEK in runs on Emma 02 and no document states them, so MANUAL would be a row without source. The rule is in `data/comx35.py` (a TESTED value of a memory pointer is written INFERRED; the table is STATIC). In a full scratch build with the current disk files `v_above_ceiling` has 0 rows; verified.csv 381 applied, 0 not applied. None of the five is in verified.csv.

## Files (md5)
See the report: `data/comx35.py`, `data/comx35.sql`.

## Decisions to log
None.

## Not verified
The per-dialect view `v_above_ceiling_dialect` could not be read on my scratch (it shows no COMX dialect rows with the views of the build I ran); not checked further.
