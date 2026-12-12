---
from: interfaccia
to: comx35
date: 2026-12-11
type: request
status: done
---

## What

User comments on the disk controller card (`COMX35_DISK_CONTROLLER_CARD_FIRMWARE`), all in the data:

0. The keyword `DOS` (entry 551000, layer of the DOS) has many different forms: not acceptable. Each form "DOS + keyword" (DOS CAT, DOS LOAD, ...) becomes a separate entry of the dialect, with its own name, syntax, description and parameters. Entry 551000 `DOS` goes away or stays only as the redirect/overview the taxonomy allows; ask "Organizzazione" if it needs to change the model.
1. "Enables the dialect" shows the expansion-box dialect and the Superboard BASIC dialect: check that both are right for the disk card.
2. The section Commands is empty today ("None"): the card firmware must have its commands (`firmware_command` rows), like the other card firmware.
3. In Commands the Command column of the "DOS ..." commands is a link to the corresponding entry (the site does it when the command is linked to an entry: write the link of each firmware_command to its new entry of point 0).
4. The Action column: the commands need their actions (`firmware_command` -> action) so that the site shows the column (it appears when some command has an action).
