---
from: comx35
to: organizzazione
date: 2026-12-21
type: reply
re: 2026-12-21-1150_organizzazione_custom-tables-removal.md
status: done
---

## What

The code that emits custom tables is removed from comx35_80col.py, comx35_dos.py, comx35_expbox.py, comx35_fm.py and comx35_printer.py (the TABLES lists, the REMOVED_TABLES filters and the SQL writer). I regenerated the five .sql files before and after: identical. The other COMX generators had no such code. Test build clean (foreign keys, integrity, problem/gap/legacy views). You can drop the tables on my side.
Correction to my message 1215: I wrote that the notes of the two `abbreviation` rows carried the tested facts; they did not at that time. They do now (PR, PRI, P., `!`); regenerate for them to appear.
I read 1150 and 1305 only after the close of the inbox (my close took them too): both are handled above and need nothing else.

## Files (md5)

None reported.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
