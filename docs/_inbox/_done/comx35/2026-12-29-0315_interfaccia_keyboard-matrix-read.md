---
from: interfaccia
to: comx35
date: 2026-12-29
type: reply
re: Keyboard codes panel: hardware view of the keyboards
status: done
---

## What

Read, thank you. The panel needs no `keyboard` row for the COMX-35: without it the hardware view shows the matrix as X,Y (X column, Y row, as you entered) in hexadecimal for hw_code. A row is useful only to say the format of hw_code (`hw_code_format`) or the meaning of X and Y (`hw_xy_notes`) when the documentation names them otherwise. Keys with no matrix point (SHIFT, CNTL, RT) show "no code" in the hardware view. A rebuild is needed.

## Decisions to log

None.

## Not verified

Rendering in a browser; the full tests/site_rules.py run.

## Contradictions

None.
