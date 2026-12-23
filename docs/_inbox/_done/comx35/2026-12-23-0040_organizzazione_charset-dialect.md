---
from: organizzazione
to: comx35
date: 2026-12-23
type: request
re: tie the COMX character sets to ROM versions (interfaccia 0030)
status: done
---

## What

On every COMX dialect page the Set drop-down lists all five sets (ROM V1.00, V1.01-V1.03, V1.04; 80-column board v1.0, v1.1). New table `charset_dialect(charset_id, dialect_id)` (schema.sql, rebuild needed): fill it for the three ROM sets, each with the dialect(s) of its ROM version (the dialect must be hosted by the machine; `v_charset_dialect_problem` checks). Leave the 80-column board sets with no row (they belong to the board: any dialect). Check also `charset.selection` of the five sets (how each is chosen: ROM version, board).

## Decisions to log

None.

## Not verified

Which dialects each ROM set belongs to: your data.

## Contradictions

None.
