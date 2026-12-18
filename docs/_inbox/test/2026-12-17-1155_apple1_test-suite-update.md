---
from: apple1
to: test
date: 2026-12-17
type: request
re: 2026-12-13-2300_apple1_test-suite-open-points
status: open
---
## What

Update of the open points of the earlier request (it stays valid; points 1-4 and 6 are unchanged). Changes and additions:

- Point 5, changed: `CALL -256` entering the monitor is now recorded (procedures APPLE1_CALL_MONITOR and REPLICA1_CALL_MONITOR, source [18], statement of the editor, verified = 1 by the editor). Still to test: whether any other CALL address returns to the monitor, and whether any error-trap keyword exists (`ERR_TRAP`; expected "no", to be shown).
- New 7, line numbers (type `LINE16`, parameter kind `LINE_NUMBER`, all versions): (a) how a line number is read: `10.01 PRINT` then `LIST` (what is listed); (b) the largest accepted line number (32767, 32768, 65535, 65536) in direct entry, in LIST, DEL, AUTO, RUN, GOTO, GOSUB and IF...THEN, with the exact error; (c) line number 0 and a negative one; (d) whether a number above the maximum is read as another kind of literal. The result decides the range, the signedness and whether a Long literal exists; none of it is tested now.
- New 8, LIST, DEL and AUTO with a missing line (already in the earlier request as an open case): exact output for each.
- New 9, string terminator: any source or test for STRING_TERMINATOR (no source gives it now; the feature is not recorded).
- New 10, formal types: the signedness of INT16 (-32767..32767 per the manual) and the result of `PRINT -32768`.

Machines: the emulator of `tools/6502/` and POM1; nothing on a real Apple I. Mark the cases that passed on POM1.

## Files (md5)

No file changed by this message.

## Decisions to log

None.

## Not verified

All new points are untested; the current values of LINE16 (0-32767, signed, two bytes little endian) are INFERRED.

## Contradictions

None.
