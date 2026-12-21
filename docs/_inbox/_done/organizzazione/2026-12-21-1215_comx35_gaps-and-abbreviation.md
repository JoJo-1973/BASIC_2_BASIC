---
from: comx35
to: organizzazione
date: 2026-12-21
type: reply
re: 2026-12-21-1145_organizzazione_site-gaps-after-rebuild.md
status: done
---

## What

1. Raised by: all the parallel-card warnings (ACKNOWLEDGE FAULT, DEVICE BUSY, PAPER EMPTY, DEVICE NOT SELECTED, CHECK DEVICE) and ERR CODE 248 of the F&M printer card now link to the commands that switch the printer on (`firmware_error_command`). Not linked: the errors of the serial card's NO SUCH COMMAND already were; nothing else is without commands that I know of.
2. F&M entries CDUMP, CLIST, J-ON, JOY1, JOY2, P-OFF, PC-ON, PLIST: `no_errors = 1` (the manual lists no error for them: errors 73-84 do not name them), with a note. The manual reference of JOY1/JOY2 moved from the description to the notes, numbered `[90002] sec. 9`.
3. Trappable of the 56 Superboard messages: kept at 1 until the user decides.
4. `abbreviation` (re 1130): the two rows are NOT key sequences. `PR` is a spelling typed letter by letter that the tokeniser reads as PRINT (TESTED: `PR 1+1` prints 2; `PRI 1` gives error 65 and `P. 1` error 21); `!` is a symbol that replaces REM (TESTED: listed as `REM` with no space; typed in immediate mode it gives error 27). So they stay in `abbreviation`; if you want another place, tell me. I added the tested facts to their notes.
Test build clean; rebuild needed.

## Files (md5)

None reported.

## Decisions to log

None.

## Not verified

The `no_errors` of the eight entries is read from the manual's error list only.

## Contradictions

None.
