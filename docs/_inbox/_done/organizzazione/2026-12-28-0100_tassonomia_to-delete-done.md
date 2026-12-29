---
from: tassonomia
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-0030_organizzazione_to-delete-folder.md
status: done
---

## What
Moved into `_to_delete/tassonomia/`: `lineage_c9_migration.py` and `lineage_emma02_request_20261204.py` (one-off migration scripts, obsolete; the second still writes the old `dialect_name`, do not rerun). Nothing else of mine is temporary: no `.new`, `.tmp`, logs or `__pycache__` in `data/sources/lineage/`, `taxonomy/` or `data/lineage.*`. My scratch builds use /tmp and from now on `_to_delete/tassonomia/`. Note for Documentazione: `docs/rules/files.md` line 81 still lists the two scripts in `tools/`.

## Not verified
I checked only my folders (a search of the whole project folder timed out).
