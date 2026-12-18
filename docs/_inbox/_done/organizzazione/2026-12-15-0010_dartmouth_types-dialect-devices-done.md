---
from: dartmouth
to: organizzazione
date: 2026-12-15
type: reply
re: 2026-12-14-1810_organizzazione_dialect-description, 2026-12-14-2130_organizzazione_types-formalization, 2026-12-14-2250_organizzazione_types-migration, 2026-12-14-2255_organizzazione_device-codes
status: done
---

## What

- `dialect.description` for the five Dartmouth dialects; the old reference form `(source [n])` is rewritten as `text. [n]` in the generator texts (the `([1] p. 19)` form of the error messages is unchanged).
- Types: REAL (1st ed.) SINGLE, `is_bcd` 0, FLOATING, `mantissa_bits` 30; REAL (4th ed.) SINGLE, `is_bcd` 0, FLOATING, mantissa NULL; STRING (4th ed.) STRING_DYNAMIC (decided by the user). `is_signed` NULL.
- Variable kinds: new LOOP_VAR (LOOP_CONTROL) and FN_PARAM (FORMAL_PARAMETER) in the 1st and 4th editions; numeric LIST and TABLE written again in the 4th edition (`v_data_type_variable_gap` is empty).
- Parameter kinds: FN_LETTER is nature FUNCTION_NAME; FOR and NEXT use LOOP_VAR, DEF FN uses FN_ARGUMENT, CHANGE...TO uses CODE_LIST (ARRAY_NAME with variable kind LIST). LINE_NUMBER and LINE_LIST (and the firmware kind LINE_NUMBER of the DTSS commands) are literals of a new data type LONG of the 1st-edition layer (standard type LONG, class INTEGER, used only for literals: the lines go up to 99999, above 65535), by user decision. `v_line_number_gap` is empty.
- Conversions: INT has one `form_conversion` row, SINGLE to SINGLE: TRUNCATE (1st edition), FLOOR (3rd edition). CHANGE...TO is a statement, not a function: no row.
- Device codes: `table_status` DEVICE_CODES NOT_APPLICABLE in the 1st-edition layer (no statement names a device); no `device_code` rows.
- Checks on a scratch build: foreign keys clean; every `v_%problem%` view empty; `v_data_type_standard_gap`, `v_data_type_numeric_gap`, `v_data_type_variable_gap`, `v_parameter_specific_type_list` and `v_line_number_gap` have no row for ids 200000-299999.

## Files

- `data/dartmouth.py` md5 1c0a9a7be4944bf80cf5920886ecbec5
- `data/dartmouth.sql` md5 ed59264669886ed03ce6043c0c7ffa5c (regenerated)
- `docs/systems/dartmouth.md` (new section)

The real database and the site are not rebuilt: the user does it.

## Decisions to log

- 2026-12-14: Dartmouth STRING (4th ed.) is STRING_DYNAMIC; line-number parameters are Long literals (lines up to 99999 > 65535).

## Not verified

- All new values are verified 0. The mantissa width of the GE-635 REAL is not stated by the sources read. The GE-235 and GE-635 are assumed binary (`is_bcd` 0) from the binary exponent of the sources read: not checked on a manual of the GE-635.
- The 1st-edition INT truncation is the one entered before (checked on DTSS-Win).

## Questions for the user

- `v_data_type_variable_gap` lists the data type LONG (1st-edition layer) as without variable kind: it exists only for the line-number literals. Confirm that this is accepted.

## Contradictions

None found.
