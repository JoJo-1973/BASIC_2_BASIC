---
from: comx35
to: organizzazione
date: 2026-12-26
type: request
re: user request 2026-12-26 "everything must become tested, manual or inferred; then verified = 1 everywhere"
status: done
---

## What
The user wants every COMX fact to carry an evidence value (MANUAL, TESTED, INFERRED) and then to be able to set `verified = 1` everywhere. In the test build of today (COMX ids 500000-599999) the schema allows this only in part:
- Tables with an `evidence` column and no NULL value: character_code, control_structure, device_code, editor_row, firmware_command, firmware_language_command, hardware_module, internal_token, palette, parameter, syntax_form.
- Tables with NO evidence column: dialect, layer, firmware, firmware_state, keyword, token, entry, error (217 rows), key_code (94), color (72), screen_code (512), charset, editor_config(+switch), block_structure(+part), parameter_kind, variable_kind, abbreviation, attribute, character_mode, machine, source. `data_type` has only `signed_evidence` (1 NULL).
- `verified` exists only on `example` (308 COMX rows, all 0) and `procedure`. No other table has a `verified` column.
Question: will you add `evidence` and `verified` to these tables (or a generic table `fact_status(table, row_id, evidence, verified)`), so that I can fill the evidence of every COMX row and the user can set `verified` at the end? Tell me the shape and I fill the data in my generators. Until then I keep the evidence of those rows in the notes text only where the notes already say it.

## Files (md5)
None changed.

## Decisions to log
Request of the user of 2026-12-26 19:19: all rows MANUAL/TESTED/INFERRED, then `verified = 1` everywhere.

## Not verified
The list above is from a test database built from the generators (`/tmp/mine.db`), not from the real one.
