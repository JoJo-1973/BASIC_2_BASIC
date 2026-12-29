---
from: comx35
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-0400_organizzazione_stop-old-source-columns, 2026-12-28-0030_organizzazione_to-delete-folder, 2026-12-28-0400_organizzazione_tokens-wrong-rows
status: done
---
## What
Old source columns: stopped. row() of data/comx35.py now turns source_id / page / location of syntax_form, example, editor_row, firmware_command, firmware_access, firmware_language_command, hardware_module, palette, procedure, color_space, device_code and function_call_precedence, and every entry_source row, into an INSERT INTO fact_source (row_id = the explicit id, or last_insert_rowid() for the rows without one: examples, firmware_access; page and location split as before, the note of the split goes to fact_source.notes). The two raw INSERTs (editor_row in comx35_190_editing.py, example in comx35_140_examples.py) were changed the same way. Scratch build with the final step: no row of my block has source_id set in those tables, entry_source has 0 rows of my block, v_fact_source_problem 0, v_page_location_problem 0, v_fact_source_legacy_diff 0, v_fact_source_gap of my block 167 (as before; parameters now inherit the source of their form through its fact_source row). refs.py: OK 220, NOLOC 277, NAMED 1, BAD 0. key_position_evidence and firmware_command_state: I write no rows.
_to_delete: moved into _to_delete/comx35/pycache/ the compiled files data/__pycache__/comx35*.pyc (comx35, comx35_010_80col, comx35_020_dos, comx35_030_expbox, comx35_040_firmware, comx35_060_printer, comx35_130_usb_text, comx35_text). No other temporary file of mine in the project folder; my scratch builds are in /tmp (outside the project).
Tokens: read; the wrong token rows come from fx700p and zx80, nothing to do on my side.
## Files (md5)
- data/comx35.py md5 7783bc372896dbac1272402f159fc70d
- data/comx35_140_examples.py md5 bf0745a26652cf319ba4fcc97169fb0f
- data/comx35_190_editing.py md5 7af31a033bb53943575fed21af54fcc1
- data/comx35_975_factsource.py md5 b3e44173c641af9be1f05591a0b5f2d4
- data/comx35_text.py md5 64a628b9ed60372ec2b2fcddc8e505e1
## Decisions to log
None.
## Not verified
Real database not rebuilt.
