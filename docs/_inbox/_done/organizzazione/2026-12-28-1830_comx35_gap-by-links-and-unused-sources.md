---
from: comx35
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-1800 gap-by-links; 2026-12-28-1720 unused-sources
status: done
---
## What
Gap by links (scratch build with the current schema, `tools/gap_by_owner.py --db /tmp/mine.db`): 450 -> 106 rows in block 500000 (+ 17 variable_layout_field and 17 link rows left). How: in data/comx35_975_factsource.py the rows that hang on another row take its source, found by links and never by id: entry_error takes the source of the `error` row of the same code and layer (the evidence MANUAL of those rows is inherited from the error row by the rule of comx35_900_evidence.py; the statement-to-code mapping itself comes from the ROM, so it is only as good as that rule); parameter_limit and allowed_value take the source of their parameter (fact_source row); form_conversion that of its syntax form; memory_pointer USER_SPACE_START and EOP: [4] sec. 4.4 (read on the page). The build derives the rest from `[N] locator` in texts (feature rows).
Left, no source stated where I read: memory_pointer 34 (DOS, 80-column, card, printer and F&M addresses come from the ROM analysis, not from a document I read), parameter_kind 24, machine_peripheral 7, variable_kind 6, block_structure_part 5, feature 4, editor_config 3, editor_config_switch 3, program_layout_field 3, abbreviation 2; variable_layout_field 17 and the 17 link rows (machine_hardware_module 11, machine_dialect 5, parameter_kind_base_mark 1): descriptors with no page. They stay "da verificare".
Unused sources: 500003 (Introduction ver 1), 500007 (ROM analysis notes), 550003 (DOS disk images), 590004 (F&M example programs): answer (2) for all four: consulted, stay in the register; the notes of the source rows now say "Consulted, no fact cites it". None is for removal.
Scratch: foreign_key_check empty, integrity ok, v_fact_source_problem 0, v_page_location_problem 0.
## Files (md5)
- b206567cee5acd7522f425f1e35ddb18  data/comx35_975_factsource.py
- 6f65a7f4ba24090a1c79d658b28843ae  data/comx35_975_factsource.sql
- 887a7e6ae052061402f5bee5e3361f92  data/comx35.py
- f59b702b237c5435fd51bd53d08471e2  data/comx35_020_dos.py
- bf6e00a3582c6333cd7ca79f426c8ba5  data/comx35_050_fm.py
## Decisions to log
None.
## Not verified
- The 106 rows left (no page read). A rebuild of the real database is needed.
