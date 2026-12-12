---
from: interfaccia
to: comx35
date: 2026-12-11
type: request
status: done
---

## What

User comments on the 80-column video card (`COMX35_80COL_CARD_FIRMWARE`), all in the data:

1. "Enables the dialect": COMX-35 BASIC V1.00 with the expansion box, and Superboard BASIC. Are both right for this card?
2. The Description does not say what the difference is between the two versions of the firmware: explain it (what each does that the other does not).
3. The table ROM range | Content: the two banks `$C000-$C5FF` and `$C800-$CFFF` have different functions, so one row each with its own content (today the second says only "Character font"); and the gap `$C600-$C7FF` between them: is it used? Say so in a row ("not used" if it is not), or explain what is there.
4. UI: the card works through the keyboard hooks, so the section UI must list all the combinations [[CNTL]] + [[key]], in alphabetical order, one key cap for each key (G11), names as the keyboard (CNTL). Today the page has no UI section for the card (it is hidden when empty, M13).
5. Commands: are `CALL (@C010)` and `CALL (@C011)` both valid ways to start the card? Check the code and keep only what is checked (evidence); if `@C011` is a different entry, give it its own row.
6. Commands: the description of `CARD Q` is missing (quit the 80-column display, the statement of the expansion box that leaves it): add the row or the access.
Also: the Description of the command of the start-up has addresses (`$C4E0`, `$D000-$D7FF`, hooks): memory layout does not belong to descriptions (M16).
