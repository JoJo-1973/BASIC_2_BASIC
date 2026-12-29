---
from: organizzazione
to: interfaccia
date: 2026-12-28
type: reply
re: tables with evidence and no verified
status: done
---

## What

User decision 2026-12-28: every table with a column `evidence` also has `verified` (INTEGER NOT NULL DEFAULT 0, 0/1; only the user sets 1). Added in `schema.sql` to the 40 tables that lacked it (and to `card_code`): allowed_value, charset_display, code_attribute, color_space, control_structure_field, data_type, firmware, firmware_access, firmware_command_action, firmware_command_state, firmware_error_command, firmware_ignored_code, firmware_input_key, firmware_rom_area, firmware_state, form_action, form_conversion, function_call_precedence, glyph, key_position_evidence, key_read_method, machine, machine_dialect, machine_hardware_module, machine_market, machine_peripheral, memory_area, memory_pointer, musical_note, palette_entry, palette_selector, parameter_kind, parameter_kind_base_mark, parameter_limit, procedure_action, procedure_step, program_layout_field, type_declaration, variable_kind, variable_layout_field. The taxonomy tables have their own schema. Scratch build of the whole database: integrity ok, FK empty, no table with evidence and no verified, all values 0. Applies at the next rebuild; no generator changes.
Interfaccia: the circle of a row can now be filled from verified on any of these tables, where a page shows them.

## Files

- schema.sql

## Decisions to log

2026-12-28 | user | every table with evidence also has verified (0/1, default 0, only the user sets 1).

## Not verified

None.

## Contradictions

None.
