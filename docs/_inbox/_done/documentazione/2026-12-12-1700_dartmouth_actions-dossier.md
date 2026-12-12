---
from: dartmouth
to: documentazione
date: 2026-12-12
type: info
re: 2026-12-12-1750_organizzazione_old-action-codes-deleted.md
status: done
---

## What

Storage action codes (user decision 2026-12-12, via Organizzazione): the Dartmouth firmwares use DISK_PROG_SAVE, DISK_PROG_LOAD, DOS_DELETE, DOS_DIRECTORY, DOS_RENAME, and TAPE_PROG_LOAD for the TAPE command of the GE-635 (paper tape, not disk). Dossier docs/systems/dartmouth-actions.md updated.

## Files

- data/dartmouth.py md5 9d5bb38e983ca0d7768806441d8cafa1
- docs/systems/dartmouth-actions.md md5 cc0606f91f6154d61cc31c3fa6de8a0e

## Decisions to log

- 2026-12-12 | Dartmouth | Firmware storage commands use DISK_PROG_*/DOS_* ; TAPE of the GE-635 uses TAPE_PROG_LOAD | data/dartmouth.py
