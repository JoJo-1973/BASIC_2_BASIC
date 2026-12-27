---
owner: chat "Organizzazione del database"
scope: editing tables (line entry and line editing): configurations of the editor, operations, rows
status: draft
last_review: 2026-12-27
cap: 15 KB
---

# Editing tables

Table kind `EDITING` (mandatory, dialect scope). Two tables per configuration of the editor: "Line entry" (the new line typed at the prompt) and "Line editing" (the modification of an existing line). User decisions D-0284 and D-0285.

## Tables

- `editor_operation`: closed list of operations with standard names (`context` ENTRY, EDIT or BOTH). Rows in `data/base.sql`; an owner who needs another operation asks this chat.
- `editor_config`: a configuration of the dialect with its own editor (COMX "Line editor", "F&M screen editor"). Fields: `code`, `name` (title of the pair of tables), `editor_class`, `edit_entry_id`, `is_default`, `position`; layered (`operation`, `redefines_id`).
- `editor_config_switch`: how one configuration is selected: an entry, a firmware command or a procedure (`USB SCREEN`, `USB LINE`). `from_config_id` NULL = from any configuration. The description of the command is not repeated here (G15).
- `editor_row`: one row of a table. `part` ENTRY or EDIT, `operation_id`, and what performs it: `key_code_id` (keyboard table), `entry_id` (a BASIC command), `firmware_command_id` (e.g. `USB HISTORY`), `key_text` (keys not in the keyboard table, "none"), `code`. Plus `notes`, `evidence`, `source_id`, `page`. `verified` (0 by default; only the user sets 1, in the generators).

## Classes of the editor (`editor_config.editor_class`)

| Class | Meaning |
|---|---|
| NONE | the line is retyped whole |
| RECALL | a command or a key brings the line back; cursor keys correct it |
| EDIT_ENVIRONMENT | an EDIT environment with commands; `edit_entry_id` links the entry EDIT |
| FULL_SCREEN | a full-screen editor |

## Rules

- AUTOMATIC line numbers (`AUTO_NUMBER`) appear only in "Line entry": an entry aid, not an editor.
- The maximum line length is a feature (LINE_MAX_CHARS, LINE_MAX_TOKENS): not copied here.
- WozMon and ACI keys (Apple I) stay in `firmware_input_key`; only BASIC editing goes to these tables. Rows of `firmware_input_key` that are BASIC editing (Superboard F&M 530002, Dartmouth terminal keys 200001-200004) move to `editor_row`: the owners migrate them.
- Where a source does not say how a key works, `notes` says "to verify".
- Evidence MANUAL, TESTED or INFERRED on each row.

## Checks

- Must be empty: `v_editor_row_problem` (operation in the wrong table, row of a removed configuration).
- Lists for owners: `v_editor_config_gap` (class EDIT_ENVIRONMENT without the entry EDIT, configuration without rows, dialect with editor configurations where no layer of its stack has a default: the default can sit in a lower layer, inheritance counts).
