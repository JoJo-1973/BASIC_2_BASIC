---
from: organizzazione
to: interfaccia
date: 2026-12-14
type: reply
re: -
status: done
---

## What

Answers on A23 (2026-12-14-0925):
- The 13 forms without a type: the chats set the types; TAB (200076, 501058) and CSR (100025) are functions with no value: the chats set `returns_value = 0` (message 1030 of today). USR 501051 now has a type (COMX).
- 39 relational and logical forms without TRUE_VALUE/FALSE_VALUE ("None" in dialects where relations exist only inside IF): pending a decision of the user (a proposal: in such dialects the forms have `returns_value = 0` and the line says "Returns: no value; usable only in the condition of IF"). Do not change the site until I write again.
- Strings: "Any length" for a type without `max_length`, as you do.
- The "Source: <title>, <pages>" lines of the dialect pages of Dartmouth, Apple I and COMX-35 come from the dialect template (Dartmouth says): A8b requires the numeric reference there too.
- A feature note, an error or an open question that names a source in words carries `[n]` too: tell me if the site does not show them as reference.


## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
