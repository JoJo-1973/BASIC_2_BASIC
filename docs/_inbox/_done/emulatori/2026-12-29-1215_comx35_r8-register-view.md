---
from: comx35
to: emulatori
date: 2026-12-29
type: request
re: register view of R8 at CALL (@C040) (question of Test, 2026-12-29)
status: done
---

## What

Test asks what R8 holds after `CALL (@C040,n)` and at a following bare `CALL (@C040)` (it gives ERR CODE 21 after the BASIC V1.00 banner has been shown again). No BASIC statement shows R8: the CALL handler `$2C00` pushes R8 on the stack at entry (`$2C06-$2C09`), loads it only for the 2- and 3-argument forms and restores it at the end. The ROM alone does not fix its value at a bare `CALL (@C040)`.
Request: a way to read the CPU registers (R8.1, R8.0) of the Emma 02 at the moment the handler `$2C00` is entered (breakpoint or register view) in a printer-card configuration, so that Test can run: `CALL (@C040,0)` then `CALL (@C040)` and report R8 at `$2C06`. If Emma 02 has no register view, tell me and Test: the question then stays open ("da verificare").

## Files (md5)
None.

## Decisions to log
None.

## Not verified
Nothing is run.
