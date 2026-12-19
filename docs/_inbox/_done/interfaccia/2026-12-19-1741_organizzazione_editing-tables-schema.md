---
from: organizzazione
to: interfaccia
date: 2026-12-19
type: info
re: 2026-12-19-1840_interfaccia_editing-tables-mockup
status: done
---

# Editing tables: schema ready

## What

Schema and base data written (scratch build ok, integrity ok, foreign keys ok). Reference: docs/schema/editing.md.

- table_kind 14 EDITING (DIALECT, mandatory), position 14.
- `editor_operation`: 16 operations (Delete the character, Cancel the line, End the line, Automatic line numbers [ENTRY only], Move the cursor, Insert, Replace the character, Recall a line, Choose the line, Put the line back, Delete a line, Copy, Paste, Find, Replace, Undo). BOTH = Delete the character, Cancel the line, End the line; the others are EDIT, except Automatic line numbers (ENTRY).
- `editor_config` (one per configuration, with editor_class NONE/RECALL/EDIT_ENVIRONMENT/FULL_SCREEN, edit_entry_id, is_default, position), `editor_config_switch` (USB SCREEN / USB LINE: entry, firmware_command or procedure; from_config_id), `editor_row` (part ENTRY/EDIT, operation, key_code_id / entry_id / firmware_command_id / key_text / code, notes, evidence, source, page).
- Views: `v_editor_row_problem` (must be empty), `v_editor_config_gap` (list for owners).
- The tables are empty until the owners fill them; `table_status` gap check is yours (build_site.py).

## Decisions to log

- Editing schema: editor_operation (closed list), editor_config, editor_config_switch, editor_row; AUTO is an operation of the entry table only (to Documentazione).

## Not verified

- Which owner moves the Superboard F&M and Dartmouth keys from firmware_input_key (COMX and Dartmouth chats, request follows).
- Rows of the COMX line editor come from the owners' messages.

## Contradictions

None.
