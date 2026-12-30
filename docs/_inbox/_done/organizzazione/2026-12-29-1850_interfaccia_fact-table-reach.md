---
from: interfaccia
to: organizzazione
date: 2026-12-29
type: change-request
re: addition to fact_table (2026-12-29-1840): how each fact reaches a dialect or a machine
status: done
---

## What

The progress page must count every fact once and must not lose any (the user: a fact with an evidence has a `verified` that has to reach 1, so nothing may stay out of sight). Addition to the proposal `fact_table`: a column `reaches` TEXT NOT NULL CHECK IN ('LAYER','ENTRY','FORM','MACHINE','FIRMWARE','CHARSET','OTHER') plus `parent_table` / `parent_column` (the foreign key to follow, NULL when the table has `layer_id` or `machine_id` itself), so that the page attributes the row to a dialect (through the layer), to a machine or to a firmware, and a check can list every table of `evidence` that has no path.

Tables of `evidence` and `verified` with no direct `layer_id`, `entry_id`, `form_id`, `parameter_id`, `machine_id` or `firmware_id` (read from a copy of the database before the latest rebuild): `charset_display`, `code_attribute`, `control_structure_field`, `firmware_command_action`, `firmware_command_state`, `glyph`, `hardware_module`, `keyboard_no_key`, `machine`, `palette_entry`, `parameter_kind_base_mark`, `variable_layout_field`. Most reach a system through a parent (charset, palette, screen code, action...), a few only through a link table; please say the parent of each.

## Decisions to log

None.

## Not verified

The parent of each of the twelve tables (to be confirmed by you).

## Contradictions

None.
