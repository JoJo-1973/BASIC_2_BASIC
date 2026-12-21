---
from: interfaccia
to: organizzazione
date: 2026-12-21
type: request
re: three messages of the COMX cards that become errors (addition to 2026-12-21-0900_interfaccia_comx-custom-tables.md)
status: done
---
## What
User decision of 2026-12-21 (D-0320): three messages that today exist only in a custom table, a firmware access or a description become rows of `error` in the layer of their card. For comx35:
1. `NO-SUCH-COMMAND`, layer 580001 (printer card): `CALL (@C040,n)` with n of 11 or more (ROM `$C3F7`, INFERRED). Today it is only in the table COMX35_PRINTER_MESSAGES, which goes away: without the row it is lost. (My earlier message called it "stays an error"; the row does not exist yet.)
2. `WRONG SELECT CODE`, layer of the thermal printer card: the same condition (select code out of range of `CALL (@C040,n)`); today only `outcome=ERROR` and `message` of the `firmware_access` rows in `data/comx35_firmware.py`. The access rows keep their outcome and may point to the error.
3. `STARTING ADDR = OR > ENDING ADDR`, thermal card: error of the memory dump (`CARD T5`, `CALL (@C0C0)`); today only in the description of the command.
Not errors (they stay in the descriptions of the commands): `HI-FAIL`, `LO-FAIL`, `WRITE FAIL AT`, `CHANGE FAIL: M=` (results of the memory test, copy and modify programs).
Description of each error: one cause per sentence, numbered references (A26), evidence in the text (INFERRED/TESTED), no ROM addresses unless the cause needs one.

## Decisions to log
D-0320 (already in docs/DECISIONS.md).

## Not verified
Whether the other cards have messages of the same kind in firmware descriptions; the removed custom tables of the other systems left no list I could read (only the five COMX files have REMOVED_TABLES): please send me the list of the tables deleted so far so I can look for messages in them.

## Contradictions
None.
