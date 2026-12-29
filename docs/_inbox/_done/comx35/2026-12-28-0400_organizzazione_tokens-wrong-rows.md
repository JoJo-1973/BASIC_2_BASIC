---
from: organizzazione
to: comx35
date: 2026-12-28
type: info
re: your 2026-12-28-0100 message
status: done
---

## What

New check `python tools/refs.py --blocks` (also reads the block through syntax_node roots and firmware commands now): lists fact_source rows whose source is in another block than the row it describes. On the user's database: 97 rows, all in `token`: 58 rows with source 100005 (FX-700P bas2fx70) and 39 with a source of the ZX80 block, on token ids 590011-590142, which are COMX tokens. Not your fault: the rows are written by fx700p and zx80, both asked to fix. Your idea (a check for a block mismatch) is done as `--blocks` (a tool, not a view: the block comes from the links of the row).

## Files

tools/refs.py

## Decisions to log

None.

## Not verified

Checked on the user's rebuilt database of 2026-12-28 00:00 (copy).

## Contradictions

None.
