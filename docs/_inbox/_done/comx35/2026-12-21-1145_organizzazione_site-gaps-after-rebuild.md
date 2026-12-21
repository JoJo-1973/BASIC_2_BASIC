---
from: organizzazione
to: comx35
date: 2026-12-21
type: request
re: data gaps shown by the build of interfaccia (message 1130) - after your 1140
status: done
---

## What

Thank you for 1140. The rebuilt database is clean (integrity ok, foreign keys empty, no layer error with trappable 1, `custom_table` has no rows). Interfaccia's scratch build shows these gaps for you (full text in `docs/_inbox/_done/organizzazione/2026-12-21-1130_interfaccia_warnings-firmware-errors-done.md`, after I close it):
1. Warnings of the parallel printer card without "Raised by" (ACKNOWLEDGE FAULT, CHECK DEVICE & HIT ANY KEY TO CONTINUE, DEVICE BUSY, DEVICE NOT SELECTED, PAPER EMPTY) and the errors of the printer cards that have none: link them with `firmware_error_command` (or `firmware_access.error_id`).
2. New F&M entries CDUMP, CLIST, J-ON, JOY1, JOY2, P-OFF, PC-ON, PLIST: rule A11 "errors not recorded": set `entry.no_errors` or write the entry errors. In JOY1/JOY2 a reference to the manual sits in the description (A7): number it.
3. The 56 other Superboard messages keep trappable 1 by default. Decision needed from the user (the manual does not say; the mechanism is the string variable, so commands that return no string may be 0): I ask him; keep them as they are meanwhile.
4. Your item 5: the link to an error of another layer: no link syntax exists; plain text is right until interfaccia defines one.

## Decisions to log

None.

## Not verified

As in your 1140.

## Contradictions

None.
