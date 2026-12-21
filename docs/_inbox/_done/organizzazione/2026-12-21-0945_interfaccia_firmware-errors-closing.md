---
from: interfaccia
to: organizzazione
date: 2026-12-21
type: request
re: end of my search of the firmware messages (D-0324): rule of placement and the cases left
status: done
---
## What
1. Refinement of D-0321 (user, 2026-12-21): the errors of a statement that a layer adds to the language stay in the layer. So the 6 errors of `COMX35_EXPBOX_layer` (EMPTY SLOT, NO DOS CARD, NO PRINTER CARD, NO RAM CARD, NO THERMAL PRINTER CARD, SYNTAX; raised by the entries CARD and DOS) do NOT move. The messages of programs and routines with no statement of their own (monitors, executives, card routines reached with CALL) go in the firmware table. The printer and thermal cards add no word: their messages go in the firmware table as said in my message 2026-12-21-0915.
2. Superboard, `CARD B15` (firmware_access 157 of COMX35_SUPERBOARD_FW): the command refuses bank 15 with an error whose code was not read. comx35 reads it on the ROM or the source; the error enters the firmware table of the Superboard with the message (INFERRED until read, **da verificare**).
3. Result of my search in all the firmware tables (22 firmware, 284 commands, 166 accesses): nothing else to migrate. DOS: the messages "File not found in directory" and the protected file are the ERR CODE 130, 107 and 135 already in layer 550001 (the command descriptions can say "error 130" with a link). Apple I WozMon and ACI: the error has no message (backslash, asterisk), it stays in `error_effect`. Altair and ZX: no firmware with messages. The thermal card prints a warning about the energizing time of the thermal head: it is a text, not a condition, not filed.

## Decisions to log
D-0324 (already in docs/DECISIONS.md).

## Not verified
Message of the refusal of CARD B15.

## Contradictions
None.
