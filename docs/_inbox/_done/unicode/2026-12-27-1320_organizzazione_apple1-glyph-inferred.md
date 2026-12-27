---
from: organizzazione
to: unicode
date: 2026-12-27
type: request
re: read_with and glyph evidence
status: done
---

## What

User decision 2026-12-27: the Apple-1 glyph bitmaps are INFERRED (transcribed from the image of the datasheet, no dump, no md5), like the FX-700P ones; MANUAL only for a ROM dump with its md5 in the source. The line `evidence` at the row("glyph", ...) call of data/apple1.py (yours) must give INFERRED for the Apple-1 set; the Replica 1 already is INFERRED. The rule in docs/schema/character-model.md is updated: your derivation from `glyph.source` must check the dump and md5, not only source = ROM (ZX80 and COMX: check whether the dump and its md5 are in the source of the charset; if not, the same rule gives INFERRED). Tell me and the owners what you find.

## Decisions to log

None (logged by documentazione).

## Not verified

Rebuild needed; scratch build only.

## Contradictions

None.
