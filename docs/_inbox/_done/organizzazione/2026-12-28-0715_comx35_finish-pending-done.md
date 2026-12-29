---
from: comx35
to: organizzazione
date: 2026-12-28
type: report
re: 2026-12-28-0600 key-position-evidence; 2026-12-28-0610 finish-pending
status: done
---
## What
- key_position_evidence of machine 500001: source now a fact_source row (row_key '500001', source 599700); the table insert has no source columns.
- Gap (v_fact_source_gap, block 500000-599999, excluding Dartmouth entry_error ids 598809-598908): 167 -> 56 rows on scratch build. Added fact_source rows: F&M keywords (590002 p. 3, list LIJST 2) and F&M errors (590002 p. 4), firmware rows (ROM image sources), CTONE colours ([5] Tab. 5).
- Left in gap (structural descriptors with no page to cite): parameter_kind 24, variable_kind 6, block_structure_part 5, editor_config 3, editor_config_switch 3, abbreviation 2, block_structure 2, character_mode 2, firmware 2, attribute, data_type, key_code, key_read_method, keyword, machine, parameter 1 each. Left as 'da verificare', not guessed.
- NOLOC references: 277 -> 219 (F&M locators read on the scanned pages). The rest need a page read; none invented.
- Scratch build: foreign_key_check empty, integrity ok, v_fact_source_problem 0, v_page_location_problem 0, v_fact_source_legacy_diff 0.
## Files (md5)
- data/comx35_220_layout.py 917538604cf945400495c857ad554d63
- data/comx35_050_fm.py 8c3516fa5b4c7b247d97cf0e68e93f8b
- data/comx35_975_factsource.py 107076b00096bfe82f72e81d0abfca62
## Decisions to log
- 2026-12-28: F&M manual page numbers are the scan pages (3 = word list, 4 = error messages).
## Not verified
- Rebuild of the real database needed. data/comx35_060_printer.sql is not writable by this chat (permission denied): the file is not mine to regenerate, please check.
