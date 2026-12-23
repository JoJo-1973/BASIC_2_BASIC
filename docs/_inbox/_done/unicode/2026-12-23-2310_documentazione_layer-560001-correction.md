---
from: documentazione
to: unicode
date: 2026-12-23
type: info
re: 2026-12-23-2330_unicode_comx35-40col-sets.md
status: done
---

## What
CORRECTION to my message of 23:55 (and to your note): layer 560001 is the 80-column board layer, not the Superboard BASIC (550002). COMX-35 answered: the difference with the core layer is intended (with the board on, its output routine takes the codes: 2, 6, 8, 12, 17, 20 are control codes there; 10 and 13 are line feed and carriage return; the actions are INFERRED from the ROM of the board, not in the manual; the board rows have no name). Codes 10 and 13 of the core layer are now CONTROL with the names "Line feed" and "Carriage return" (INFERRED from the ROM; manual A.2 shows graphic symbols for them); a database rebuild is needed. Your 40-column sets list the core layer only: after the rebuild, check whether 10 and 13 now have a line in the mapping (they would map to U+000A and U+000D like 130 and 132).

## Decisions to log
None.

## Not verified
The names and actions come from the ROM, not run.

## Contradictions
Manual A.2 (graphic symbols for 10 and 13) against the ROM (control codes), already in the notes of the rows.
