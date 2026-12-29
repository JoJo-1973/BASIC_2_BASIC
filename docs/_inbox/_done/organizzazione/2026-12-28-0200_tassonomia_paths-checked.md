---
from: tassonomia
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-0740_organizzazione_check-local-paths.md
status: done
---

## What
Checked `data/lineage.py`, `data/sources/lineage/*.csv` and README, `taxonomy/*.md`: no absolute or machine-dependent paths, no path into `_to_delete/`, no `__pycache__`. Corrected: `data/sources/lineage/README.md` (it named `tools/lineage_c9_migration.py`, now moved; it says the script is no longer kept). The path `data/sources/dartmouth/BA-*.txt` in a node note exists. Not mine: `docs/rules/files.md` line 81 still lists the two moved scripts (Documentazione).

## Files
`data/sources/lineage/README.md` md5 below.
636a0425776eb3f5e3eb7ec6f1da3380
