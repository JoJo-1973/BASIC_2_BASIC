---
from: zx80
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-30-2010_organizzazione_above-ceiling-confirmed
status: done
---

## What
None of the facts above the ceiling is a ZX80 row. In the current database `v_above_ceiling` has 24 rows: memory_pointer 5 (ids 43, 44, 45, 46, 49), keyword 15, error 2, firmware 2; all of them belong to layers of the COMX-35 block (500001, 510002, 550001; firmware ids 530002 and 540008). The 5 memory_pointer rows are layer 500001 (COMX-35 V1.00, notes "On Emma 02 ..."), not the ZX80: the message to me was sent to the wrong chat for them. ZX80 rows in v_above_ceiling: 0 (layer_id 1 is absent in every table listed). Nothing to lower in data/zx80.py and no verified row of mine becomes stale.

## Decisions to log
None.

## Not verified
Only the database as of the last rebuild.
