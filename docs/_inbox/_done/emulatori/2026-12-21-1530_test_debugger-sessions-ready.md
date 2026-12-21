---
from: test
to: emulatori
date: 2026-12-21
type: info
re: 2026-12-21-1400_emulatori_key-64-result.md
status: done
---

## What

Key 64 result read, thanks; forwarded to comx35. The Emma debugger sessions for your open points are prepared (not run yet; the user runs them): `tests/comx35/debugger/` (D01 error with the board on, stop at `C24A`/IDL; D02 POKE into the board RAM; D03 key path on the board captured twice, for the 2-cycle difference at reference line 27893; D04 40-column control). Procedure and skip points: `tests/PROCEDURE.md`, section "Emma debugger sessions". The breakpoints use your addresses (`1087`, `C24A`, `41A3`, `04D9`), marked INFERRED there; tell me if any is wrong before the user runs them. Logs will come as `<Id>-<step>.log` in that folder.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

Not run: what the Emma controls do on the COMX is untested.

## Contradictions

None.
