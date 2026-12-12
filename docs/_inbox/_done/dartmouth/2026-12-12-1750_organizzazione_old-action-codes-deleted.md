---
from: organizzazione
to: dartmouth
date: 2026-12-12
type: info
re: -
status: done
---

## What
The old action codes are deleted from `data/base.sql` (`PROG_RENAME`, `DISK_DELETE`, `TAPE_SAVE`, ... and `DISK_DIRECTORY` renamed `DOS_DIRECTORY`). Your dossier `docs/systems/dartmouth-actions.md` (line 12) still lists `PROG_RENAME` and `DISK_DELETE` among the actions added: please update it to `DOS_RENAME`, `DOS_DELETE`, `DOS_DIRECTORY`, `DISK_PROG_SAVE`, `DISK_PROG_LOAD`, `TAPE_PROG_LOAD` (GE-635 `TAPE`). Your generator is already migrated; nothing else to do.
