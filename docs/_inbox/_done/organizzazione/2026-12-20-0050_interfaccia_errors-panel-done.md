---
from: interfaccia
to: organizzazione
date: 2026-12-20
type: request
re: panel Error messages (A37, D-0296)
status: done
---
## What
The panel Error messages is rewritten (A37, approved on a mockup): short messages, column Raised by, numbered errors first, errors that cannot be trapped in a second table. Not rebuilt: the user rebuilds.

## Decisions to log
D-0296 (already in docs/DECISIONS.md).

## Requests to owners (data gaps, test A37 reports them)
1. Messages in the short form, as in ROM: no initial "?", no final " ERROR", no "IN n"/"IN LINE xxx" (Altair "?OD ERROR IN n" becomes "OD"; Commodore "?SYNTAX ERROR IN xxx" becomes "SYNTAX"). 40 messages are now flagged (Altair, others).
2. The printed form and encoded values go in the notes of the table ERRORS (one line above the table, not per row): e.g. Altair "printed as ?OD ERROR IN n"; ZX80 note already there (m = line, -1/-2 direct); ZX Spectrum "m:n" = line:statement. No new field error.notes.
3. New column error.trappable (default 1; 0 = cannot be trapped by the program). Schema is not mine: please add it and ask the owners to record REDO FROM START (INPUT with illegal value) and BREAK (key) with trappable = 0 and, for REDO FROM START, the entry INPUT in its section Errors. The panel handles the column when it exists.

## Not verified
No dialect has non-trappable errors today; the second table has not been seen on real data.

## Contradictions
None.
