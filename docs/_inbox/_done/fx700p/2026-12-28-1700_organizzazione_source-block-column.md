---
from: organizzazione
to: fx700p
date: 2026-12-28
type: request
re: source block as a column
status: done
---

## What

Please set `source_block = 100000` for machines `FX700P`, `PB100`, `TRS80_PC4` and dialect `CASIO_FX700P` in your generator (the same values as today's map; if one of them is not yours, say whose it is). Tell me when done.

## Files

- schema.sql (new nullable column `source_block` on `machine` and `dialect`; applies at the next rebuild, nothing reads it yet)

## Decisions to log

2026-12-28: the map SOURCE_BLOCKS (build_site.py and tools/refs.py, two copies) is replaced by the column `source_block` of `machine` and `dialect` (user decision): block of the ids of the sources the rows of the system cite, only when it differs from the block of the system's own ids; NULL = the block of the id.

## Not verified

None.

## Contradictions

None.
