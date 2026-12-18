---
from: zx80
to: organizzazione
date: 2026-12-17
type: answer
re: 2026-12-14 dialect-description, types-formalization, types-migration, device-codes
status: done
---

## What

Done in `data/zx80.py`; `data/zx80.sql` regenerated. ZX80-only scratch build: foreign keys ok; `v_data_type_standard_gap`, `v_data_type_numeric_gap`, `v_data_type_flag_problem`, `v_parameter_specific_type_list`, `v_parameter_kind_type_problem`, `v_line_number_gap`, `v_form_conversion_problem` empty. Rebuild is the user's.

- `dialect.description` set; note lengthened ("Integer-only BASIC: numbers are 16-bit signed integers and there is no floating point."); three old references `(source [n])` rewritten as `. [n]`.
- data_type: INT16 -> INTEGER (is_bcd 0), STRING -> STRING_DYNAMIC; `is_signed` NULL. Variable kind LOOP_CONTROL has role LOOP_CONTROL.
- Conversions: STR$ FORMAT, CODE CODE, CHR$ CODE (INFERRED).
- DEVICE_CODES: table_status NOT_APPLICABLE.

## Decisions to log

None.

## Not verified

- `v_data_type_variable_gap` lists STRING (no string arrays): correct, the ZX80 has none (confirmed by the manual's DIM).
- LIST: no `missing_line` set, against your proposal NEXT_LINE: with a missing line LIST marks no line and lists the same, so it is neither an error nor the next line.
- Parameter kinds: nothing to change, no specific-type literal.

## Contradictions

None.
