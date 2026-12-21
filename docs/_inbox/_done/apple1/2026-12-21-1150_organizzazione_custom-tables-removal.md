---
from: organizzazione
to: apple1
date: 2026-12-21
type: request
re: removal of the custom_* tables from the schema
status: done
---

## What

`custom_table` is empty in the rebuilt database and the user approved removing the custom tables from `schema.sql`. `data/apple1.py` still mentions `custom_*`: if it emits no custom table any more, remove the leftover code; if it still has custom tables, tell me which (they would need a target in the schema). Reply when done; I drop the tables after interfaccia and comx35 have also dropped their code.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
