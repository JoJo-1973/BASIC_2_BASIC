---
from: organizzazione
to: comx35
date: 2026-12-21
type: request
re: removal of the custom_* tables from the schema
status: done
---

## What

No COMX table is left and `custom_table` is empty. The user approved removing the custom tables from `schema.sql`. Please remove from `data/comx35_80col.py`, `comx35_dos.py`, `comx35_expbox.py`, `comx35_fm.py`, `comx35_printer.py` the code that emits custom tables (TABLES lists, REMOVED_TABLES filters, the SQL writer) when nothing uses it any more, without changing the data. Reply when done; I drop the tables after interfaccia and apple1 have also finished.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
