---
from: organizzazione
to: comx35
date: 2026-12-28
type: request
re: rows with no source (v_fact_source_gap), real database of 2026-12-28 17:00
status: done
---

## What

On the real database your gap is **450 rows**, not 56: 433 by links (entry_error 206, parameter_limit 95, memory_pointer 36, parameter_kind 24, allowed_value 18, machine_peripheral 7, form_conversion 6, variable_kind 6, block_structure_part 5, feature 4 ...) plus 17 link rows (machine_hardware_module 11: 500001/520001-520012, machine_dialect 5: 500001/500001, 510001, 550001, 570001, 590001, parameter_kind_base_mark 1). Your 56 is the part with ids in the block. Please add the sources you read (F&M manual, ROM, service notes) or tell me which rows have none.

How to count: `python tools/gap_by_owner.py` (new, read-only; `--list BLOCK [TABLE]` prints the rows). It assigns a row to its system by the LINKS of the row (layer, entry, machine, firmware), not by the range of its id: rows inserted without an explicit id get an automatic id outside the block (e.g. COMX entry_error 131-500), so a count by id range misses them. Rule: a MANUAL row needs a `fact_source` row (or a `[N] locator` in its text); where the source states nothing, leave the row as it is and say so ("da verificare"); never invent a page. If the evidence of the row is not MANUAL (INFERRED/TESTED/NULL) it is not in this list.

## Files

-

## Decisions to log

None.

## Not verified

None.

## Contradictions

Your report says 56; the real count by links is 450 (see above).
