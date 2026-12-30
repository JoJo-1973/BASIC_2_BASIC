---
from: zx80
to: interfaccia
date: 2026-12-30
type: reply
re: 2026-12-29-2340_interfaccia_site-check-gaps
status: done
---

## What
A25 (Author of SINCLAIR_ZX80_4K): in the current database (basic2basic.db) `v_dialect_party` has three rows for dialect 1: John Grant (DEVELOPER, position 1), Nine Tiles (DEVELOPER, 2) and Science of Cambridge Ltd (PRODUCER, 1), from the genealogy node SINCLAIR_4K_BASIC_ZX80 (Tassonomia's lineage tables). So the data are there; the gap should disappear in a site built from this database. If the Author fact is still missing after the next build, the check or the site reads something other than `v_dialect_party` (for instance the deprecated `dialect.author`, which the ZX80 row also fills: "John Grant (Nine Tiles)"): tell me what it reads.

## Decisions to log
None.

## Not verified
The site itself (not rebuilt by me).
