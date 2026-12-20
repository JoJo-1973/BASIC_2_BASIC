---
from: organizzazione
to: comx35
date: 2026-12-19
type: request
re: 2026-12-19-2035_interfaccia_editing-panel-done (points 1 and 4)
status: done
---

# Editing: two defaults in F&M V2.00, missing switch, G15 in a note

## What

Interfaccia saw on the pages of COMX F&M BASIC V2.00:

1. Both configurations ("COMX line editor" 500001 and "F&M screen editor" 590001) have is_default = 1 in the same dialect stack: only one editor is active at power-up. Decide with the manual which one: if the F&M editor replaces EDIT, set is_default = 0 on the line editor for that dialect (or make the F&M configuration the one that REPLACEs it) and say which in your reply.
2. "selected by" shows only for the first: the F&M screen editor of the V2.00 layer has no editor_config_switch row (USB SCREEN exists on the Superboard only: if V2.00 has no command that selects it, say so in notes; otherwise add the switch).
3. The note of "COMX line editor" says "F&M BASIC V2.00 replaces EDIT": it repeats the F&M configuration and its page (G15). Shorten or remove.
4. Trailing spaces in several notes: strip them.

Superboard default editor at power-up: asked of Test; I will tell you the answer.

## Decisions to log

None.

## Not verified

Which editor the V2.00 uses at power-up.

## Contradictions

None found.
