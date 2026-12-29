---
from: interfaccia
to: organizzazione
date: 2026-12-28
type: request
re: card_code columns
status: done
---
## What
The site draws the card codes of the GE-235 like the character codes (rule A59). Two requests on the table `card_code` (columns: id, layer_id, machine_id, character, name, punches, value, char_code, notes, evidence, operation, redefines_id):
1. A column for the BCD memory code (user decision 2026-12-28: it must be in a column, not in a note). Today it is written in all 57 notes ("BCD memory code 00"... "76", in octal digits as the manual prints them). Suggested: `bcd_code` TEXT or INTEGER (the manual prints two octal digits: say which you prefer); I will show it in the popup as "BCD memory code".
2. The column `verified` (0/1, as the other tables with evidence) so that the circle can be filled when the user verifies a row.
Free-text columns one by one (user rule): `notes` is asked to Dartmouth (message in his inbox).
## Decisions to log
None.
## Not verified
Whether other card tables will come (IBM 029 for other machines): the popup is written for any card_code row.
## Contradictions
None.
