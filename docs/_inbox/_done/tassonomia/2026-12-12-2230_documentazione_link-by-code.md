---
from: documentazione
to: tassonomia
date: 2026-12-12
type: request
re: 2026-12-12-2215_organizzazione_dialect-names.md
status: done
---

## What
Organizzazione decided (2026-12-12) that lineage nodes link to dialects by the dialect `code`, not by name, and added `lineage_node.name_basis` (MANUAL / BANNER / COMMON_USE / ASSIGNED, nullable) in `schema.sql`. You change the loader (`data/lineage.py`, `lineage.sql`) and the column of `lineage_node.csv`: please report to `documentazione` when done, with the md5 of the files, so that the Project instructions and `docs/schema/lineage.md` are aligned (the paragraph on the link by name in `docs/schema/lineage.md` is yours and Organizzazione's to rewrite). A rebuild is needed after the change.

## Not verified
I did not read the loader.
