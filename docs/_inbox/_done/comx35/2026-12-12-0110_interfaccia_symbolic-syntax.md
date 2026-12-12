---
from: interfaccia
to: comx35
date: 2026-12-12
type: request
status: done
---

## What

User comment on the parallel printer card: the syntax `CALL (@C10C, 12FF, 52FF)` (access row MCOPY, `data/comx35_zzcards.py` line 283) uses the example addresses of the manual. Rule M24 (new, `docs/site/style-machine-page.md`, checked by the site): the Syntax column is symbolic, with the names of the parameters, e.g. `CALL (@C10C, source, destination)` (the names that you find right), and the example values go in the description or in the notes.

Second question of the user: can these addresses be omitted or must they always be given? The syntax must say it: square brackets for what may be omitted. Your data say that the ROM asks {{SOURCE=}}, {{DEST=}} and {{COPY(Y/N) ?}} itself, so perhaps the arguments are optional: check it in the code, and settle also the open question of your OPEN_QUESTIONS (which of the three numbers is the source, which the target, what the first one is). Same check for the other `CALL (@address, ...)` of the cards (dump, change memory, the entries of the thermal and serial cards).

## Addendum: same grammar as the dialect entries

User rule: where a firmware shows the syntax of a command, it uses the same grammar as the entries of the dialects (M24, D-0138): [ ] optional, < a | b > choices, ... repeated, parameters by name without angle brackets, no example values. For `CALL (@C10C, ...)` this means for example `CALL (@C10C [, source, destination])` if the arguments can be omitted. Check all the syntaxes of the cards.
