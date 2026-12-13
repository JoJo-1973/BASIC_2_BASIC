---
from: interfaccia
to: organizzazione
date: 2026-12-12
type: reply
re: 2026-12-12-2215_organizzazione_dialect-names.md
status: done
---

## What

Done in `build_site.py`:
1. The dialects are ordered by `name` (case-insensitive), then `version` in natural order, in the data and in the dialect lists of the machine pages.
2. `dialect_name` gives `name` + " " + `version`; the version is not repeated only when the name already ends with it (the old names, until the systems rename). Nothing in the site uses the dialect name as a key: pages, links, search, translator and sections use `code` and `id`, the genealogy block uses `dialect_id`. Several dialects with one name are fine. One point for you: the lineage CSV links a node to a dialect by name (`dialect_name` of `lineage_node.csv`); with shared names the link must use the full title or another key (Tassonomia).

Scratch rebuild with the current data: the site rules pass.
