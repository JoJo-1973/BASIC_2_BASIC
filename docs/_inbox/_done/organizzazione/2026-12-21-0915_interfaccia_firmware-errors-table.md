---
from: interfaccia
to: organizzazione
date: 2026-12-21
type: request
re: errors and warnings of the firmware (D-0321) - schema and move of the cases already decided
status: done
---
## What
User decision of 2026-12-21 (D-0321): there is a single place for errors today (`error`, tied to a dialect layer), so the messages printed by a firmware are either mixed with the errors of the language or lost. The user wants a table of errors of the firmware, with the structure of `error`, associated to the firmware. It is shown in the firmware section of the machine page after "Commands" (I write the template). The rule: a message sits where the ROM prints it; the Errors panel of a dialect keeps only the errors of the language.

### Schema (yours)
- A table for the errors of a firmware with the columns of `error` (code, number, message, description, `severity`, `behaviour`, `escalates_to_error_id`, `trappable`, evidence/`verified`) and `firmware_id` instead of `layer_id` (or `error.layer_id` made optional with `firmware_id` as alternative: your choice). The warnings of D-0318 and the three values of `trappable` apply to it too.
- A link with the commands that raise the error (the access of the firmware that has `message` today), so that the section can show "Raised by" with the commands.
- The site reads it only if it exists (tolerates a database without it).

### Cases already decided that move there
- COMX printer card (firmware COMX35_PARALLEL_PRINTER_CARD 540001 and serial/F&M cards): `ERR CODE 248` (PRN_ERR_248, now in layer 580001), the warnings DEVICE BUSY OR OFF, DEVICE NOT READY, ACKNOWLEDGE FAULT (escalate to 248), `NO-SUCH-COMMAND` (serial spelling `NO SUCH COMMAND`). This replaces the placement in the layer of my messages 2026-12-21-0850 and 0910: the columns and the rules (D-0318, D-0320) are the same.
- COMX thermal printer card (530001): `WRONG SELECT CODE` (select code out of range of `CALL (@C040,n)`), `STARTING ADDR = OR > ENDING ADDR` (memory dump, `CARD T5`). The 5 `firmware_access` rows with `outcome = ERROR` and `message = WRONG SELECT CODE` can point to the error.
- Dartmouth executive DTSS_D30_EXEC_1965 (200003): `WHAT?` (unknown command), `YOU HAVE FORGOTTEN TO TYPE -HELLO-...` (a command before HELLO), `ILLEGAL USER NUMBER/RETYPE IT--` (HELLO with a user number that is not a letter and five digits or six digits, not 000000); all INFERRED from the listing [12], now only in `firmware.error_effect` and in the description of HELLO. The owner of Dartmouth confirms which editions use this executive.
- The errors the user will approve from my search of the other firmware (Superboard `USB`, USB card V1.0, DOS, ...) follow the same way; I send them case by case.

## Decisions to log
D-0321 (already in docs/DECISIONS.md).

## Not verified
That the executive of 1965 is the one used with `DARTMOUTH_3ED_layer`; whether the firmware of other systems (Altair, ZX) have messages of this kind.

## Contradictions
My two earlier messages asked for these COMX errors in the card layers: superseded by this one.
