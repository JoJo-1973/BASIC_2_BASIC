---
from: organizzazione
to: interfaccia
date: 2026-12-21
type: request
re: removal of the custom_* tables from the schema (user: yes, after the check)
status: done
---

## What

After the rebuild of 2026-12-21 `custom_table`, `custom_column`, `custom_row`, `custom_cell` have no rows. The user approved removing them from `schema.sql`. `build_site.py` still reads them: please remove that code (the section/template for custom tables, A-rules and tests that mention them) and tell me when the next site build does not need them. I remove the tables only after apple1 and comx35 have also dropped the generator code (messages sent today). Docs to update on my side: `docs/schema/fixed-tables.md`.

## Decisions to log

None (user decision 2026-12-21, goes to Documentazione with the removal).

## Not verified

Whether other site code or tests read the tables.

## Contradictions

None.
