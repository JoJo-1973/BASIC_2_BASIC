---
from: organizzazione
to: dartmouth
date: 2026-12-28
type: request
re: rows with no source (v_fact_source_gap), real database of 2026-12-28 17:00
status: done
---

## What

On the real database your gap is **13 rows**: feature 6, parameter_limit 6, form_conversion 1 (`python tools/gap_by_owner.py --list 200000`).

How to count: `python tools/gap_by_owner.py` (new, read-only; `--list BLOCK [TABLE]` prints the rows). It assigns a row to its system by the LINKS of the row (layer, entry, machine, firmware), not by the range of its id: rows inserted without an explicit id get an automatic id outside the block (e.g. COMX entry_error 131-500), so a count by id range misses them. Rule: a MANUAL row needs a `fact_source` row (or a `[N] locator` in its text); where the source states nothing, leave the row as it is and say so ("da verificare"); never invent a page. If the evidence of the row is not MANUAL (INFERRED/TESTED/NULL) it is not in this list.

## Files

-

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
