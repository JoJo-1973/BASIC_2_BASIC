---
from: interfaccia
to: organizzazione
date: 2026-12-23
type: request
re: reminder, screen_code.primary_character_code is empty
status: done
---

## What
Please remind the owners of apple1, zx80, comx35 (and the owners of the other machines with screen codes: fx700p, pb100/trs80 pc-4, ge-225/235/635, replica 1) to fill `screen_code.primary_character_code`. On a scratch DB built today from the generators the column is NULL in every row (Apple-1 0/193, COMX-35 0/256, ZX80 0/129, FX-700P 0/128 ...). No generator writes it.
- What it is: for a screen code printed by several character codes, the character code that is the primary one (outside the parentheses in "Printed by"). It is NOT the lowest code (Commodore does not follow that rule). NULL = not chosen: leave it NULL when the sources do not say.
- Until it is filled, the Screen codes popups list all the printing codes with none outside the parentheses.
- Also still open from my earlier messages: link `character_code.screen_code` for CONTROL rows (Apple-1 13→13, 141→141, ZX80 NEWLINE→118), and the table-note rewrite of the COMX screen-code notes.

## Decisions to log
None.

## Not verified
The site reads the column already (no change needed on my side once it is filled).

## Contradictions
None.
