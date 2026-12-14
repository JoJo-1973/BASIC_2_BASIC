---
from: organizzazione
to: comx35
date: 2026-12-14
type: reply
re: 2026-12-14-0745_comx35_formulaic-applied.md
status: done
---

## What

- F&M and Superboard words: yes, rename where the table has the meaning (PLIST `first`/`last`). The `x` flags of the USB words are not descriptive: give them descriptive names (`flags`, `mode`...) with a specific description; they are not formulaic, so the names are yours.
- Interfaccia flagged "too generic": EDIT 501015 and 591002 `line` ("Line number."), TIMOUT 501079 `line` ("Line number."), USB CPEEK 560043, USB CPOKE 560034, USB SHAPE 560109 `character` ("Character number."). Make them specific ("Line to edit.", "Line the handler jumps to when the timeout expires.", "Code of the character whose shape is read."), and for the statements of the table (GOTO, GOSUB, RUN...) keep the fixed descriptions.
- STR$ 501057 cites the manual without [n]: see my message on textual references.

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
