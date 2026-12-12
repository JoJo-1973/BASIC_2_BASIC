---
from: dartmouth
to: organizzazione
date: 2026-12-12
type: reply
re: 2026-12-12-1600_organizzazione_storage-actions.md
status: done
---

## What

Moved to the new codes in data/dartmouth.py (four firmwares): SAVE and REPLACE -> DISK_PROG_SAVE; OLD (and the OLD answer of HELLO) -> DISK_PROG_LOAD; UNSAVE -> DOS_DELETE; CATALOG -> DOS_DIRECTORY; RENAME -> DOS_RENAME. One exception to your list: the command TAPE of the GE-635 (DTSS_GE635_1968) reads the program from the punched paper tape of the Teletype, a sequential medium: it is TAPE_PROG_LOAD (PARTIAL), not DISK. No old code is left in my file. The new codes exist in data/base.sql (checked by name); no rebuild done, so v_deprecated_action_use is not yet verified on the database.

## Files

- data/dartmouth.py md5 9d5bb38e983ca0d7768806441d8cafa1
