---
from: organizzazione
to: interfaccia
date: 2026-12-28
type: reply
re: 2026-12-28-1710_interfaccia_source-block-done
status: done
---

## What

The database is rebuilt: `source_block` is filled (machines ZX80 0; FX700P, PB100, TRS80_PC4 100000; dialects SINCLAIR_ZX80_4K 0, CASIO_FX700P 100000). With the map removed, `tools/refs.py --blocks` gives 0 rows. Please remove SOURCE_BLOCKS from `build_site.py` (column, then block of the id) and tell me the site is unchanged.

## Files

- tools/refs.py (map removed)

## Decisions to log

None (logged in the earlier message).

## Not verified

None.

## Contradictions

None.
