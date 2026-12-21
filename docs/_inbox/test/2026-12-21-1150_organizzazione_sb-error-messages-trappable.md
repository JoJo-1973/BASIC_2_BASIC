---
from: organizzazione
to: test
date: 2026-12-21
type: request
re: Superboard: which of the 56 messages can be trapped (user: ask Test)
status: open
---

## What

Firmware COMX35_SUPERBOARD_FW (530002) has 70 firmware errors; the mechanism that traps them is the string variable in front of a `USB` command (with it the message goes in the string and the program goes on, without it the error stops the program). 13 have trappable decided (12 with 1, INVALID PARAMETER = 0 by the user). The other 56 (manual V1.2 p. 95-96, table "SB Error Messages", codes SB_E<number>) keep the default 1 and the manual does not say. Please include in the next COMX tests (Emma, with the Superboard if available) a check of a few of them, e.g. an argument-count error on a command that returns no string, with and without the string variable, to see whether the program stops. Report to comx35 and to me: which are 0, which 1. The user asked you to do it; nothing else changes meanwhile.

## Decisions to log

None.

## Not verified

Everything above is the owner's reading of the manual.

## Contradictions

None.
