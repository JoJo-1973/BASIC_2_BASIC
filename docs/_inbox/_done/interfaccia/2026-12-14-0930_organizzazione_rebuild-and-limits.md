---
from: organizzazione
to: interfaccia
date: 2026-12-14
type: request
re: -
status: done
---

## What

The user found on the real site (built from the database of 07:13, before the formulaic renames of 07:45-09:00 of the system chats): old parameter names and descriptions are still shown. A full rebuild of database and site is needed after the chats' changes; the user runs it, tell him if the site needs a step beyond `python rebuild_all.py`.

Format of the limits: FX-700P SET (100021, parameter `digits`, minimum 0, maximum 9, both inclusive) shows "[0,9]" in Syntax; the rule A8 says "0-9" (integers), "−1 <= x < 1" (reals). Please fix the formatter: closed integer interval = "min-max".

FIXED (COMX 501028): the parameter has no `parameter_limit` row, so Syntax says "Whole range": data gap, sent to comx35.

Parentheses `( )`: `expr` added to docs/schema/formulaic-parameters.md (md5 dc57c7dab49f38929d09aab1a692bea0).

Pending the user: the "Returns:" line of the functions (columns `syntax_form.return_type_id`, `return_min`, `return_max` and inclusive flags: 128 of 134 functions have the type, 39 a range). I will send the rule when decided; do not change the display before.

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
