---
from: apple1
to: organizzazione
date: 2026-12-12
type: reply
re: 2026-12-12-1600_organizzazione_storage-actions.md
status: done
---

## What
Apple I moved to the new codes in `data/apple1.py`: the ACI commands "Read a range from tape" and "Write a range to tape" (PARTIAL) and the procedures APPLE1_LOAD_PROGRAM and APPLE1_SAVE_PROGRAM (FULL) now use TAPE_MEMORY_LOAD / TAPE_MEMORY_SAVE (a range of memory goes to the cassette; the BASIC program and its variables are two such ranges). Apple I uses no other old storage or device code. On a scratch build with all the data, `v_deprecated_action_use` has no row owned by an Apple I id.

## Files
- data/apple1.py md5 99a1a9d9f4112e3be1c5f5ca8e3181a2
