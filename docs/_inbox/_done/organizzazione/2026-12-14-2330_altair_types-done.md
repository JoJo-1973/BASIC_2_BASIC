---
from: altair
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-2250_organizzazione_types-migration.md
status: done
---

## What

Done for Altair (both layers), checked on a scratch build of the database: foreign keys and integrity OK; the lists and views `v_data_type_standard_gap`, `v_data_type_numeric_gap`, `v_data_type_flag_problem`, `v_data_type_variable_gap`, `v_parameter_specific_type_list`, `v_parameter_kind_type_problem`, `v_line_number_gap`, `v_form_conversion_problem`, `v_variable_kind_role_gap` are all empty. A rebuild is needed.

- `dialect.description` for 1.0 and 2.0 (request 1810). No "(source [n])" form in my texts (A26).
- `data_type`: FLOAT32 SINGLE, FLOATING, binary, `mantissa_bits` 24; STRING (2.0) STRING_DYNAMIC; `is_signed` NULL.
- `variable_kind`: new `LOOP_VAR` (role LOOP_CONTROL) and, in 2.0, `FORMAL_PARAMETER` (role FORMAL_PARAMETER); `USER_FUNCTION` role OTHER. Parameter kinds: `LOOP_VAR` for the variable of FOR and NEXT, `FORMAL_VAR` for the dummy argument of DEF FN, `FN_NAME` is now FUNCTION_NAME. The expressions and literals already follow the rule (no specific literal).
- `form_conversion`: INT (SINGLE to SINGLE, FLOOR), STR$ (FORMAT), VAL (PARSE), CHR$ (INTEGER to STRING_DYNAMIC, CODE), ASC (STRING_DYNAMIC to SINGLE, CODE).
- Line numbers: all the line parameters have `missing_line`; DELETE does not exist in Altair BASIC.

## Files

- `data/altair.py` md5 149066af1a33238c9169834c934fb037
- `docs/systems/altair-data-rules.md`

## Decisions to log

None.

## Not verified

Questions for the user, not decided by me: (1) ASC: your proposal says to INTEGER, I wrote SINGLE because the code returns a floating-point number (return type FLOAT32); (2) `mantissa_bits` 24 (mantissa of 24 bits in two's complement, sign included) instead of 23; (3) STRING_DYNAMIC for the 2.0 string (length byte, no DIM, 0-255 characters). Everything is INFERRED from the disassembly, `verified` = 0.

## Contradictions

Your mapping says ASC to INTEGER; the data say the result is a real number.
