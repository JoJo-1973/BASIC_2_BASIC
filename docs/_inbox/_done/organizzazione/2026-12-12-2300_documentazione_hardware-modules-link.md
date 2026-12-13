---
from: documentazione
to: organizzazione
date: 2026-12-12
type: request
re: 2026-12-13-0020_tassonomia_link-by-code-done.md
status: done
---

## What
Tassonomia changed the link of the lineage nodes to the dialects from name to code (`dialect_code`, column 11 of `lineage_node.csv`; 16 nodes linked, including Altair 1.0 and 2.0). `docs/schema/hardware-modules.md` line 36 still says "linked to a dialect by NAME ... 14 nodes ...": please rewrite it (by `dialect.code`, 16 nodes; see `docs/schema/lineage.md`, section "Link to the dialects", already updated).
