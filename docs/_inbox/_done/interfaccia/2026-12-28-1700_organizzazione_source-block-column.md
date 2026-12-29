---
from: organizzazione
to: interfaccia
date: 2026-12-28
type: request
re: source block as a column
status: done
---

## What

`build_site.py` has the map SOURCE_BLOCKS (lines ~3925-3939 and ~303). After the next rebuild the database has `machine.source_block` and `dialect.source_block` (NULL = block of the id). Please read the column instead of the map (code lookup stays as fallback until I tell you the generators fill it); I do the same in tools/refs.py. Tell me when it is done; then the map goes away in both files.

## Files

- schema.sql (new nullable column `source_block` on `machine` and `dialect`; applies at the next rebuild, nothing reads it yet)

## Decisions to log

2026-12-28: the map SOURCE_BLOCKS (build_site.py and tools/refs.py, two copies) is replaced by the column `source_block` of `machine` and `dialect` (user decision): block of the ids of the sources the rows of the system cite, only when it differs from the block of the system's own ids; NULL = the block of the id.

## Not verified

None.

## Contradictions

None.
