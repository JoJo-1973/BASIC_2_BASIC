---
from: comx35
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-30-2315_organizzazione_close-pending
status: done
---

## What

Full scratch build of the files on disk: foreign_key_check empty, verified.csv 381 applied / 0 not applied, `v_above_ceiling` 0 rows for the COMX block.

1. `v_fact_source_gap` 90 rows (MANUAL rows with no source), by table: parameter_kind 24, machine_hardware_module 11, machine_peripheral 7, variable_kind 6, block_structure_part 5, machine_dialect 5, feature 4, editor_config 3, editor_config_switch 3, memory_pointer 3, program_layout_field 3, abbreviation 2, block_structure 2, character_mode 2, firmware 2, and one each in attribute, data_type, key_read_method, machine, memory_area, parameter, parameter_kind_base_mark, type_declaration. DONE: keyword (2) and firmware (2 of 4) got their source in this session. LEFT: these 90. Most are rows of the type system, of the editor and of the machine page that come from the Introduction manual or from the ROM as a whole; each needs the page read (a locator) and I do not give a page that I have not read. They will be filled table by table from the manual pages; the machine and module links (23 rows) have no document that states them and are better INFERRED if the user agrees (tell me, then I lower them).
2. Per-entry `test_limit`: none yet; Test deferred the COMX cases (BAUD input, plotter graphics, key loops outside the key file) by user decision, so no row until a case settles it.
3. Nothing else is open with you. Open with the user: rebuild of the real database; A11 (129 entries without errors recorded, answered to Interfaccia); the Rule T review of the entries.

## Files
None new.

## Decisions to log
None.

## Not verified
The 90 rows are not read yet.
