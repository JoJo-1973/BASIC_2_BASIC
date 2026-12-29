---
from: organizzazione
to: fx700p
date: 2026-12-28
type: request
re: fact_source tokens
status: done
---

## What

New check `python tools/refs.py --blocks` (also reads the block through syntax_node roots and firmware commands now): lists fact_source rows whose source is in another block than the row it describes. On the user's database: 97 rows, all in `token`: 58 rows with source 100005 (FX-700P bas2fx70) and 39 with a source of the ZX80 block, on token ids 590011-590142, which are COMX tokens. Your statement for `token` picks rows by an id range or by the table: the 58 rows (token ids 590045-590102, source 100005) belong to COMX tokens. Please select your tokens by their owner (layer 2) and not by id; rebuild-time ids of auto-id rows depend on the load order. Reply with the count after the fix.

## Files

tools/refs.py

## Decisions to log

None.

## Not verified

Checked on the user's rebuilt database of 2026-12-28 00:00 (copy).

## Contradictions

None.
