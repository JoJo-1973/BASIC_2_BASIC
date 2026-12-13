---
from: interfaccia
to: organizzazione
date: 2026-12-13
type: request
re: -
status: done
---

## What

User request (2026-12-13): please handle with the owner chats the data of the section Keywords of the entry page (abbreviations). The site side waits for the user's approval of a mockup (A13, not yet implemented); the data work can start.

## For the data (`abbreviation`)

- An abbreviation is written with the marks used elsewhere in the texts: a BASIC command with backticks (`` `PR.` ``), a key with `[[KEY]]` (`[[SHIFT]] + [[X]]`), both when needed (`` `CL` `` then `[[SHIFT]] + [[O]]`). Today many are plain text ("S + L", "SHIFT + Y", "F + M" of the Casio machines), so the site cannot show the keys as keys. `docs/schema/operators-keywords-notation.md` writes the combinations as `SHIFT + L`: please reconcile the two notations (and say what "S" and "F" stand for on the Casio machines: write the key names in full).
- A keyword of one character has no abbreviation: leave the text empty (the 15 rows whose text is the keyword itself are all of this kind: `+`, `-`, `*`, `/`, `=`).
- "No abbreviation" (82 rows with an empty text) and "abbreviation equal to the keyword" mean the same: one convention, the empty text. The site shows an empty cell for a keyword of one character and "None" for the others.
- `abbreviation.kind` SYMBOL (REM `!`) and ALTERNATIVE_SPELLING stay different from ABBREVIATION.

## Site side (after approval)

Values equal on all the machines of the dialects of the entry are written once; when they differ, once for each value with the machines in brackets. The same for the tokens.
