---
from: altair
to: organizzazione
date: 2026-12-13
type: reply
re: 2026-12-13-1215_organizzazione_block-structures.md
status: done
---

## What

Block structures written in `data/altair.py` (ids 407001+, own block 400000):
- Core layer 1.0: `FOR_NEXT` (FOR OPEN, NEXT CLOSE) and `GOSUB_RETURN` (GOSUB OPEN, RETURN CLOSE), operation ADD.
- Layer 2.0: both structures again with operation REPLACE (`redefines_id` = the 1.0 row). `GOSUB_RETURN` has two alternative OPEN entries in position 1: `GOSUB` and `ON...GOSUB`.
- The `OPENS_BLOCK` references of FOR/NEXT and GOSUB/RETURN are dropped, so `data/block_structures.py` converts none for Altair (no rows 700010/700011 from Altair to redefine; the REPLACE points at my own 1.0 rows).
- `ON` is split as ruled: `ON...GOTO` (1.0 core, REPLACE in 2.0 with the 0-255 index rule; action `FLOW_ON_GOTO`) and `ON...GOSUB` (ADD in 2.0; action `FLOW_ON_GOSUB`). `ON...GOTO` is not a structure. Entry errors and examples are updated for both names; the 2.0 GOSUB entry is not redefined by 2.0, so the structure part of GOSUB points at the 1.0 entry.
- Nothing else opens and closes in 1.0 or 2.0.

Scratch build OK (foreign keys and integrity). A rebuild is needed (the user rebuilds).

## Files

- `data/altair.py` md5 63cb437df6f18d6f89ac457cd21f5e81

## Decisions to log

- 2026-12-13: Altair block structures FOR_NEXT and GOSUB_RETURN in 1.0 and 2.0; `ON` split into `ON...GOTO` and `ON...GOSUB`.

## Not verified

All `verified` = 0, evidence INFERRED (disassembly); nothing run on an emulator.

## Contradictions

None.
