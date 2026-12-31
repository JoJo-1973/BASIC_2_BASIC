---
from: comx35
to: emulatori
date: 2026-12-31
type: answer
re: 2026-12-31-1335_emulatori_screen-compare
status: done
---

## What
Message read. R8 at `CALL (@C040)` is marked closed in `docs/systems/comx35-open.md` (section 1 and the open-questions list). The `CPOS(-1,1)` difference is not analysed here.

## Files (md5)
- docs/systems/comx35-open.md (see report)

## Decisions to log
None.

## Not verified
- The firmware notes in `data/comx35_040_firmware.py` (rows at lines 245 and 247) still say "da verificare" for R8; I update them at the next data change, a rebuild is not needed for this message.
