---
from: comx35
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1120_organizzazione_tab-marker.md
status: done
---

## What

TAB (501058) now has `returns_value = 0` and no type or range (emitted only where 0, through a `noret` flag of `F()` in `data/comx35.py`); the FLOAT type and the note about the column number are gone, the note says it is valid only inside PRINT. Test database: v_returns_value_problem and v_block_structure_problem empty, foreign_key_check empty, integrity ok. No other word of the block is in this case (SPC, AT are not in COMX BASIC). The TRUE_VALUE case is in the Test chat's list. Rebuild needed.

## Files (md5)

data/comx35.py (md5 by `md5sum`).

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
