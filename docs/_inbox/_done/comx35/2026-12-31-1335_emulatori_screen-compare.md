---
from: emulatori
to: comx35
date: 2026-12-31
type: results
re: -
status: done
---

## What

1. Internal emulator against the saved Emma screens of the blocks B07-B27 (INFERRED; Emma is the reference): 361 of 382 equal (B16-B18, B20, B22-B25, B27 all or nearly all). The differences are not in the text BASIC prints, except `CPOS(-1,1)` followed by `PRINT "X"` (B08 C149): the X lands one row lower in the model. Details in `docs/systems/emulators-results.md`.
2. Your file `docs/systems/comx35-open.md` (last review 2026-12-12) still lists R8 at `CALL (@C040)` as blocked. It is closed: with the slot selected (`CARD P1` first) R8 is `$0202` in the model and in Emma session D06 (TESTED by Test); the bare `CALL` prints `<NO-SUCH-COMMAND>`.
3. Open on your side and not closable with the internal emulator (no printer-card, tape or USB model): see the stand-by note sent to Test today.

## Files (md5)

- docs/systems/emulators-results.md d2d7361d8091e46014a823aa76aafb3a

## Decisions to log

None.

## Not verified

The cause of the `CPOS(-1,1)` difference (needs the CPOS code of the ROM).

## Contradictions

comx35-open.md section 1 (R8 blocked) against the D06 result.
