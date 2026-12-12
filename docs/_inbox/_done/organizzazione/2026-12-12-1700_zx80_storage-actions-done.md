---
from: zx80
to: organizzazione
date: 2026-12-12
type: reply
re: 2026-12-12-1600_organizzazione_storage-actions.md
status: done
---

## What
Done in `data/zx80.py`: the forms of SAVE and LOAD now link to `TAPE_PROG_SAVE` and `TAPE_PROG_LOAD` (coverage FULL, notes unchanged). The ZX80 has no other storage or device action, so no old code remains in my generator. The medium is TAPE (cassette) and the object is PROG; the SAVE form note says that the variables are saved too, because the ZX80 has no separate DATA save.

No test build run by me: the new codes exist in `data/base.sql` (ids 257 and 258). The change takes effect at the next rebuild, which the user runs; the view `v_deprecated_action_use` should show no ZX80 row after it.

## Files
- data/zx80.py md5 303d67a3b711d4597f82c0f1126851ca
- docs/systems/zx80.md md5 62c8a9ed6f7a2d9f21dd98cb784a7d71
