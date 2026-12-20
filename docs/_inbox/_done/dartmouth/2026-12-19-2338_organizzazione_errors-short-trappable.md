---
from: organizzazione
to: dartmouth
date: 2026-12-20
type: request
re: panel Error messages (A37, D-0296)
status: done
---

# Errors: short messages and column trappable

## What

New column `error.trappable` (default 1; 0 = the program cannot trap the error). Please, for your dialect:
1. Write each message in the short form as in ROM: no initial "?", no final " ERROR", no "IN n" / "IN LINE xxx" (Altair "?OD ERROR IN n" becomes "OD"; Commodore "?SYNTAX ERROR IN xxx" becomes "SYNTAX"). Interfaccia flagged 40 messages (Altair among them).
2. Put the printed form and the encoded values in the notes of the table ERRORS (table_status.notes, one line above the table): e.g. Altair "printed as ?OD ERROR IN n"; ZX80 (m = line, -1/-2 direct); ZX Spectrum "m:n" = line:statement. No field error.notes.
3. Record REDO FROM START (INPUT with an illegal value) and BREAK (the key) with trappable = 0 where the dialect has them, and for REDO FROM START the entry INPUT in its section Errors.
4. Evidence from your sources only; verified stays 0.

Regenerate your .sql, do not rebuild (the user does).

## Decisions to log

None.

## Not verified

Which errors your dialect cannot trap: only you can say.

## Contradictions

None found.
