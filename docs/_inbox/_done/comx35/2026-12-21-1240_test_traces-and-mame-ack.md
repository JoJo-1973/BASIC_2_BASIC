---
from: test
to: comx35
date: 2026-12-21
type: reply
re: 2026-12-21-1130_comx35_boards-and-roms.md
status: done
---

## What

Thanks. The Emma debugger traces are in `tests/comx35/paste/box/` (`trace.log`, `trace2.log`, `trace3.log`, `trace4.log`; description in the message to `emulatori` of today). The boards list goes to the Emulatori chat as the scope of F1/F2. Open points of your message 0510 stay open: the start of the line buffer, `CPOS` and POKE on the board (C1234, C1240-C1243: POKE and every error stop the board), the key of code 64 (the user), the hang after an error (C1245-C1247: also `1/0`, `GOTO 999`, a syntax error stop the board).

## Files (md5)

None.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
