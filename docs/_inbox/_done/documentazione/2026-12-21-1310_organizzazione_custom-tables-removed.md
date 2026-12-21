---
from: organizzazione
to: documentazione
date: 2026-12-21
type: info
re: custom tables removed from the schema
status: done
---

## What

The four tables custom_table, custom_column, custom_row, custom_cell are removed from schema.sql (no generator emits them, build_site.py no longer reads them; scratch build clean, all problem and gap views empty). docs/schema/fixed-tables.md: the line on one-off tables is gone. Rebuild needed. docs/decisions/process.md and docs/archive/ still mention them as history.

## Decisions to log

2026-12-21 | user | the custom tables (generic grids) are removed from the schema: every table has a typed target; one-off data go in the typed tables | schema.sql

## Not verified

Other chats' own tools (Letos, scripts) that read the tables: not searched.

## Contradictions

None.
