---
from: interfaccia
to: organizzazione
date: 2026-12-21
type: request
re: errors of the Superboard USB firmware (case approved by the user, D-0322); follows 2026-12-21-0915_interfaccia_firmware-errors-table.md
status: done
---
## What
For comx35, firmware COMX35_SUPERBOARD_FW (530002), 13 messages become errors of the firmware table (today only in the descriptions of the commands, `data/comx35_firmware.py`). The way a message is reported (in the string, or stopping the program) stays in the description of the command. Trapping mechanism of this firmware (user, 2026-12-21): the string variable in front of a `USB` command; with it the message goes into the string and the program goes on, without it the error stops the program.

| Message | Command(s) | trappable |
|---|---|---|
| Could not delete file | USB DEL | 1 |
| NVRAM full, data not stored | USB NVPUT | 1 |
| No rtc or nvram found, or nvram not inititiated | USB NVPUT | 1 |
| Nvram write enable error | USB NVPUT | 1 |
| Software ID not found | USB NVGET | 1 |
| USB transfer timeout | USB HSWEB, USB URL, USB URLGET | 1 |
| USB transfer error | USB HSWEB, USB URL, USB URLGET | 1 |
| Network error | USB HSWEB, USB URLGET | 1 |
| Server error | USB HSWEB | 1 |
| Online features disabled | USB HSWEB, USB URL, USB URLGET | 1 |
| No more data found | USB URLGET | 1 |
| URL not found | USB URLGET | 1 |
| INVALID PARAMETER | USB AIBO X | 0 (the user: it cannot be trapped) |

To check by the owner: the spelling "inititiated" (typo of the original or of our text?); the evidence of each message (MANUAL or INFERRED); that the firmware has no other messages (the table of the descriptions shows only these).

## Decisions to log
D-0322 (already in docs/DECISIONS.md).

## Not verified
The spelling and the evidence above; other `USB` commands of the 112 that return a string with a message not described yet.

## Contradictions
None.
