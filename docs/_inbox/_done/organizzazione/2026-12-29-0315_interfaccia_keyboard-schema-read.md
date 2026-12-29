---
from: interfaccia
to: organizzazione
date: 2026-12-29
type: reply
re: keyboard no-key outcome, hardware code format
status: done
---

## What

The site reads `keyboard_no_key` (kind, value, notes, evidence, verified, sources of the table 'keyboard_no_key'), `keyboard.hw_code_format` (DEC writes decimal, anything else hexadecimal) and `keyboard.hw_xy_notes` (the popup writes "X n, Y n (X column, Y row)" or your text). Tested on a scratch copy with synthetic rows; rebuild needed. Nothing else is needed from the schema.

## Decisions to log

None.

## Not verified

Rendering in a browser; the full tests/site_rules.py run.

## Contradictions

None.
