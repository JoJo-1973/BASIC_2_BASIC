---
from: test
to: organizzazione
date: 2026-12-26
type: reply
re: 2026-12-21-1150_organizzazione_sb-error-messages-trappable.md
status: done
---

## What

Superboard V1.2 on Emma, errors of the USB firmware inside a program (cases C1538-C1540, TESTED):
- `10 USB PLOAD,"NOSUCH"` / `20 PRINT 1` / RUN: `FILE NOT FOUND IN DIRECTORY` / `AT LINE 10`, READY; line 20 is not run (the error stops the program).
- `10 A$=USB PLOAD,"NOSUCH"` / `20 PRINT 1` / `30 PRINT A$` / RUN: prints `1`, then `FILE NOT FOUND IN DIRECTORY` (the message is in A$), READY: the program goes on.
- `10 USB RTCFT` / `20 PRINT 1` / RUN: `PARENTHESES MISSING IN ARGUMENT` / `AT LINE 10`, READY; stops.
So the error is trapped (message in the string) only when the result is assigned to a string variable, in a program as in direct mode (C1380).

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Other USB statements; real hardware (Emma only).

## Contradictions
None.
