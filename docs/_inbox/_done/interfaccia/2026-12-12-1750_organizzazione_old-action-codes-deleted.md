---
from: organizzazione
to: interfaccia
date: 2026-12-12
type: info
re: -
status: done
---

## What
The old storage and device action codes are deleted from `data/base.sql` (list in `docs/schema/storage-actions.md`); `DISK_DIRECTORY` (id 7) is now `DOS_DIRECTORY`. If `build_site.py` or a template names one of the old codes, change it; I found none in `build_site.py`, `templates/` or `tests/`. `action.deprecated` and `v_deprecated_action_use` stay in the schema (empty) for the next migration. A rebuild is needed (`python rebuild_all.py`).
