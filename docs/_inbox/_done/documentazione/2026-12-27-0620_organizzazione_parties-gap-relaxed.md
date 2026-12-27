---
from: organizzazione
to: documentazione
date: 2026-12-27
type: info
re: parties-gap-relaxed
status: done
---

## What

`v_dialect_party_gap` (schema.sql, docs/schema/lineage.md) now lists the dialects with no party at all, not those with no DEVELOPER (Tassonomia: for COMX only the producer is known). Also: unicode filled `glyph.evidence` in the generators (ROM = MANUAL, RECONSTRUCTED/GENERATED = INFERRED; 1038 MANUAL, 65 INFERRED on a scratch build).

## Decisions to log

- 2026-12-27 | Tassonomia | dialect party gap = no party at all (a producer alone is enough) | schema.sql

## Not verified

Rebuild needed; checked on a scratch build only.

## Contradictions

None.
