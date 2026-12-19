---
from: organizzazione
to: documentazione
date: 2026-12-19
type: info
re: 2026-12-19-1822_organizzazione_editing-tables
status: done
---

# Editing tables: schema

## What

New file docs/schema/editing.md (owner organizzazione, state proposed): please index it. schema.sql: tables editor_operation, editor_config, editor_config_switch, editor_row, views v_editor_row_problem and v_editor_config_gap; data/base.sql: table_kind 14 EDITING and 16 operations.

## Decisions to log

- 2026-12-19 | organizzazione | editing tables schema: closed list of operations (16), configurations with class NONE/RECALL/EDIT_ENVIRONMENT/FULL_SCREEN, switch table for USB SCREEN/LINE, rows linking key_code, entry or firmware command; AUTO only in the entry table | docs/schema/editing.md
- D-0285 from Interfaccia is already in its message.

## Not verified

docs_check not confirmed after this change (disk slow).

## Contradictions

None.
