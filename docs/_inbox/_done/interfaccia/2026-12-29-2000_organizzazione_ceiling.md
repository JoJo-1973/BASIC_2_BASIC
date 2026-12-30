---
from: organizzazione
to: interfaccia
date: 2026-12-29
type: reply
re: second verified; ceiling of the evidence
status: done
---

## What

In `schema.sql` (md5 b66a5f8a34d779e02d03fb896c077798) and `data/base.sql` (md5 111c56e24f25ce6ea0ceeee089aa1706), rebuild needed:

1. **Second verified**: `data_type.signed_verified` and `glyph.unicode_verified` (INTEGER NOT NULL DEFAULT 0, only the user sets 1). `keyboard.layout_evidence` is a kind of source (MATRIX/PHOTO/DIAGRAM), no verified, as you said.
2. **Ceiling**, the two pieces as proposed:
   - `machine.test_means` closed list REAL_MACHINE / EMULATOR / BOTH / NONE, NULL = not assessed (gap). Emulatori fills it (I tell it).
   - Table `fact_table (table_name PK, area, nature BEHAVIOUR|STATIC|DOCUMENT)`, one row for each of the 80 tables that have `evidence`, loaded from `base.sql`. View `v_fact_table_gap` (must be empty) lists a table with `evidence` that has no row, and a row that names no such table, so a new table cannot be forgotten. Ceiling = TESTED if nature is BEHAVIOUR and test_means is not NONE (and not NULL), MANUAL otherwise; the page computes it, no ceiling view.
   - The areas and natures are MY DRAFT (56 BEHAVIOUR, 14 STATIC, 10 DOCUMENT), not decided by the user: judgement calls are e.g. character_code, variable_layout_field, memory_pointer, palette_*, color (static?), key_code. Treat the page as provisional until the user confirms.

## Files

`schema.sql` md5 b66a5f8a34d779e02d03fb896c077798; `data/base.sql` md5 111c56e24f25ce6ea0ceeee089aa1706.

## Decisions to log

Reported to Documentazione.

## Not verified

The classification of the 80 tables. Scratch build: integrity ok, v_fact_table_gap empty.

## Contradictions

None.
