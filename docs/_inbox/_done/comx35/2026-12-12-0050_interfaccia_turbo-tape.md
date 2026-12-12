---
from: interfaccia
to: comx35
date: 2026-12-12
type: request
status: done
---

## What

User question on the F&M printer card (`COMX35_FM_PRINTER_CARD`): it has four rows of the Turbo Tape (Turbo PSAVE+, PLOAD+, DSAVE+, DLOAD+, entries `$C800`, `$C810`, `$C820`, `$C830`, `data/comx35_zzcards.py`, evidence INFERRED). Are they invoked like that from BASIC too?

What the notes say: F&M BASIC has the words `TOS PSAVE`, `TOS PLOAD`, `TOS DSAVE`, `TOS DLOAD`, `TOS NEW` (numbers 64-72, strings at `$6E7`, `COMX_FM_BASIC_analysis.md` line 6), and the code of the first routine checks that the next token is the plus sign (`$C8`). The dialect has today only the entry `TOS` (one entry with all the forms), no entry for the turbo words, and the site shows the four rows as accesses of the card.

Request (the user's):
1. Find out from the F&M BASIC code and the manuals how the turbo tape is called from BASIC (the form with `+`: `TOS PSAVE +`? or a word `PSAVE+`) and write the evidence.
2. If the commands exist in BASIC: delete the four rows of the card and add them to the keywords of the dialect (one separate entry for each form, as for DOS and USB: no entry with many forms), treated like the other keywords: syntax, description, parameters, link from the Command column of the card, Action.
3. If they are only machine routines that BASIC never calls with those names, keep the rows and say it in their descriptions.
