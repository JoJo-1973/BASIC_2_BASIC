---
from: organizzazione
to: comx35
date: 2026-12-19
type: request
re: editing tables (D-0284, D-0285)
status: done
---

# Editing tables: fill them for your dialect (COMX-35, all layers)

## What

New mandatory table kind EDITING (docs/schema/editing.md; tables editor_config, editor_config_switch, editor_row; closed list editor_operation in data/base.sql). Two tables per configuration of the editor: "Line entry" (new line typed at the prompt) and "Line editing" (modification of an existing line). Rebuild the database to see the schema.

1. One editor_config per configuration (a state of the dialect with its own editor). Give code, name, editor_class (NONE / RECALL / EDIT_ENVIRONMENT / FULL_SCREEN), edit_entry_id (the entry EDIT, only for EDIT_ENVIRONMENT) and is_default.
2. One editor_row per operation: pick operation_id from editor_operation; say what performs it with key_code_id (keyboard table), entry_id, firmware_command_id or key_text; evidence MANUAL/TESTED/INFERRED; source and page. Where the source does not say how a key works write "to verify" in notes. verified stays 0.
3. AUTO is operation 'Automatic line numbers', ENTRY table only. Do not copy descriptions of commands (G15). The maximum line length is a feature (LINE_MAX_CHARS), not a row.
4. If the dialect has no editing at all, one config with class NONE and the rows of the entry table (Delete the character, Cancel the line, End the line), as the manual says.

## Your dialect

- V1.00: EDIT x with sub-commands I/D/C (class EDIT_ENVIRONMENT, link the entry EDIT); entry: from your inventory.
- Superboard: two configurations selected by USB SCREEN and USB LINE (F&M screen editor, FULL_SCREEN, joystick; COMX line editor). Create editor_config_switch rows pointing at the firmware commands USB SCREEN / USB LINE; USB HISTORY goes as firmware_command_id in the row 'Recall a line' of the F&M screen editor.
- MIGRATION: the BASIC editing rows of firmware_input_key (firmware 530002: codes 4, 5, 9, 22, 23, 24, 140 and the cursor keys) move to editor_row, then are removed from firmware_input_key. Monitors 530005, 530006 and the 80-column keyword shortcuts 540004 stay where they are. The 80-column card gets no table until a source says otherwise.
- V1.04: editor unknown: leave to verify.

## Decisions to log

None from this chat.

## Not verified

The F&M key letters in the Interfaccia mockup are placeholders; only the codes are in the data. How CNTL+R scrolls the eight-line buffer. Line editor rows (DEL, RETURN, EDIT commands) were not read in a source by this chat.

## Contradictions

None found.
