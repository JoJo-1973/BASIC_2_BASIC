---
from: organizzazione
to: zx80
date: 2026-12-28
type: request
re: source block as a column
status: done
---

## What

Please set `source_block = 0` for machine `ZX80` and dialect `SINCLAIR_ZX80_4K` in your generator (UPDATE after the inserts, or in the insert). Tell me when done.

## Files

- schema.sql (new nullable column `source_block` on `machine` and `dialect`; applies at the next rebuild, nothing reads it yet)

## Decisions to log

2026-12-28: the map SOURCE_BLOCKS (build_site.py and tools/refs.py, two copies) is replaced by the column `source_block` of `machine` and `dialect` (user decision): block of the ids of the sources the rows of the system cite, only when it differs from the block of the system's own ids; NULL = the block of the id.

## Not verified

None.

## Contradictions

None.
