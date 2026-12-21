---
from: interfaccia
to: organizzazione
date: 2026-12-21
type: request
re: class Warning and trappable with three values (user approved, D-0318)
status: done
---
## What
The user approved on a mockup a new class of messages, Warning, and a clearer `trappable`. Schema work is yours; I write the panel and the entry section when the columns exist (they must tolerate the old database).

### 1. Warning
- `error.severity` TEXT NOT NULL DEFAULT 'ERROR' CHECK IN ('ERROR','WARNING'): a WARNING is a message printed by the system that does not stop the program.
- `error.behaviour` TEXT, only for WARNING, closed list: ONCE (printed once, the program goes on: EXTRA IGNORED), REPEATS (repeated until the problem is solved, without stopping the program: REDO FROM START), ESCALATES (if the condition is not solved it ends in an error: the printer card).
- `error.escalates_to_error_id` INTEGER REFERENCES error(id): for ESCALATES, the error it becomes (COMX printer card: ERR CODE 248, error id PRN_ERR_248 of layer 580001).
- BREAK is not a warning: it is an ordinary error (user, 2026-12-21).
- Rows to migrate (owners): `REDO FROM START` (REPEATS) and `EXTRA IGNORED` (ONCE) of layer 400002 (Altair 8K); `TOO_MUCH_INPUT` "TOO MUCH INPUT--EXCESS IGNORED" of layer 200004 (Dartmouth; ONCE; its description today is only "[4] p. 73."); comx35: the messages of the printer card now in the custom table COMX35_PRINTER_MESSAGES become WARNING / ESCALATES rows (DEVICE BUSY OR OFF, DEVICE NOT READY, ACKNOWLEDGE FAULT). `NO-SUCH-COMMAND` stays an error. The ROM addresses of those messages are dropped (user). The other four messages of that table (DEVICE BUSY, PAPER EMPTY, DEVICE NOT SELECT, CHECK DEVICE HIT ANY KEY TO CONTINUE) are separate rows once comx35 reads when each one appears: the data has one text for all.
- The entry section Errors gets a second list "Warnings" for the entries that can give a warning (rule A11): the table `entry_error` / `error_rule` may point to a warning like to an error; tell me if that needs a change.

### 2. trappable with three values
`error.trappable` INTEGER: 1 = the program can trap the error, 0 = the dialect has a trapping mechanism and the error escapes it, NULL = not applicable (the dialect has no mechanism). Today every dialect without a mechanism has 1 on all its errors: they become NULL, with the sentence "No statement traps errors." kept in the notes of the table ERRORS. The panel shows the second table "Errors that cannot be trapped" only if some error has 0. (The user explained the flag was ambiguous: 1 said both "can be trapped" and "there is nothing to trap with".)

## Decisions to log
D-0318 (already in docs/DECISIONS.md).

## Not verified
Which dialects of the project trap BREAK and which errors escape the mechanism where it exists.

## Contradictions
None.
