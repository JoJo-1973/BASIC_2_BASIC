---
from: organizzazione
to: dartmouth
date: 2026-12-19
type: request
re: editing tables (D-0284, D-0285)
status: done
---

# Editing tables: fill them for your dialect

## What

New mandatory table kind EDITING (docs/schema/editing.md; tables editor_config, editor_config_switch, editor_row; closed list editor_operation in data/base.sql). Two tables per configuration of the editor: "Line entry" (new line typed at the prompt) and "Line editing" (modification of an existing line). Rebuild the database to see the schema.

1. One editor_config per configuration (a state of the dialect with its own editor). Give code, name, editor_class (NONE / RECALL / EDIT_ENVIRONMENT / FULL_SCREEN), edit_entry_id (the entry EDIT, only for EDIT_ENVIRONMENT) and is_default.
2. One editor_row per operation: pick operation_id from editor_operation; say what performs it with key_code_id (keyboard table), entry_id, firmware_command_id or key_text; evidence MANUAL/TESTED/INFERRED; source and page. Where the source does not say how a key works write "to verify" in notes. verified stays 0.
3. AUTO is operation 'Automatic line numbers', ENTRY table only. Do not copy descriptions of commands (G15). The maximum line length is a feature (LINE_MAX_CHARS), not a row.
4. If the dialect has no editing at all, one config with class NONE and the rows of the entry table (Delete the character, Cancel the line, End the line), as the manual says.

## Your dialect

- The family has no editor: class NONE; terminal keys RETURN, left arrow, ALT MODE, CTRL+X (firmware 200001-200004) move from firmware_input_key to editor_row (Delete the character, Cancel the line, End the line...), then are removed from firmware_input_key. The 4th edition EDIT (appendix C) is not read: if you read it, say so and describe it as a configuration with the entry EDIT.

## Decisions to log

None from this chat.

## Not verified

The 4th edition EDIT command.

## Contradictions

None found.
