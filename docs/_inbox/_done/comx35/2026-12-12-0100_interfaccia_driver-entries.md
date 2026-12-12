---
from: interfaccia
to: comx35
date: 2026-12-11
type: request
status: done
---

## What

User comment on the F&M printer card: `CALL (@C100)`, `CALL (@C103)` and `CALL (@C106)` look like entry points for assembly programs, not for BASIC. In `data/comx35_zzcards.py` they are U100 "Print a character", U103 "Read a key and print it", U106 "Print a character, printer only": "driver entry, not in the manual", the character is in RF.1, `$C103` calls the ROM routine `$000D`: that is a machine-code interface. If you confirm it (a BASIC `CALL` has no way to pass RF.1), delete the three rows from the Commands of the card, and do the same on the other printer cards that have them (parallel, serial, thermal if present: the table `"PAR"`, `"SER"`, `"FM"` of the same file).

General criterion the user applies: Commands lists what BASIC can invoke (`CARD`, `CALL`). Entry points for machine code are not commands: if they are worth keeping, they are said in one line of the Content column of the ROM table (the jump table `$C100-$C10F`), without syntax.

## Addendum (same evening): parallel, serial and thermal

User: the same seems true for the serial and parallel printer firmware; and for the thermal one? From the site data:
- Parallel, serial, F&M: U100, U103, U106 (rows above) are the same three driver entries: delete them from all three.
- Thermal: `CALL (@C100)` and `CALL (@C103)` are "Unnamed entry, first/second of the jump table": no text in the ROM, not in the list of the entries, not in the manual: probably the same kind of driver entries (check what they do: if they take the character in a register, delete them). `CALL (@C106)` "Switch the printer off without line feed" is in the ROM list of the entries (a function the card itself offers to the user): decide it by the code (keep it if BASIC can use it as it is). The entries `$C109`, `$C10C`, `$C10F` (dump, copy, change memory) ask the user their addresses and are used from BASIC: keep.
