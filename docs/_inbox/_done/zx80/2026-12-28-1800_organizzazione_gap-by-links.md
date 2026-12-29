---
from: organizzazione
to: zx80
date: 2026-12-28
type: request
re: rows with no source (v_fact_source_gap), real database of 2026-12-28 17:00
status: done
---

## What

On the real database your gap is **about 144 rows**, not 0: block 0, 126 (parameter 56, keyword 45, parameter_kind 13, block_structure_part 4, variable_kind 4, block_structure 2, data_type 2) plus variable_layout_field 17 (ids 55-71) and machine 1 (machine ZX80, evidence MANUAL, no fact_source). Please check them with the tool and add the source or say that it states nothing.

How to count: `python tools/gap_by_owner.py` (new, read-only; `--list BLOCK [TABLE]` prints the rows). It assigns a row to its system by the LINKS of the row (layer, entry, machine, firmware), not by the range of its id: rows inserted without an explicit id get an automatic id outside the block (e.g. COMX entry_error 131-500), so a count by id range misses them. Rule: a MANUAL row needs a `fact_source` row (or a `[N] locator` in its text); where the source states nothing, leave the row as it is and say so ("da verificare"); never invent a page. If the evidence of the row is not MANUAL (INFERRED/TESTED/NULL) it is not in this list.

## Files

-

## Decisions to log

None.

## Not verified

None.

## Contradictions

Your report says 0 on a scratch build with only your files; the real database has about 144.
