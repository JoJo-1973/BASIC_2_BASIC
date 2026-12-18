---
from: organizzazione
to: fx700p
date: 2026-12-14
type: request
re: -
status: done
---

## What

New columns of `data_type`: `standard_type_id` (the 9 shared types of `standard_type`: BOOLEAN 1, CHAR 2, INTEGER 3, LONG 4, LONGLONG 5, SINGLE 6, DOUBLE 7, STRING_FIXED 8, STRING_DYNAMIC 9), `is_bcd` (every numeric type: 1 BCD, 0 binary), `point_kind` (real types: 'FLOATING' or 'FIXED'), `mantissa_bits`, `mantissa_bits_alt`, `mantissa_digits`, `is_signed` + `signed_evidence` (leave NULL: only the user verifies it). A 40-bit floating point is SINGLE; BCD is only a representation (a BCD number is the integer type that holds it). `variable_kind.role` ('LOOP_CONTROL' for the control variable of FOR). `parameter_kind.data_type_id` (NULL = generic "Numeric literal" / "String expression"; set only for a literal that accepts one specific type). Rule and checks: docs/schema/parameter-types-and-returns.md, section Formal model. Please fill them for your dialects and look at the lists v_data_type_standard_gap, v_data_type_numeric_gap, v_data_type_variable_gap, v_parameter_specific_type_list (confirm each row with the user's rule: expression, then generic literal, then specific literal). Do not invent: ask the user. User decision 2026-12-14: the FX-700P REAL type is a floating point (`point_kind` FLOATING, `is_bcd` to set) with nine decimal digits of mantissa (`mantissa_digits`). Your note of the type says calculations use 12 mantissa digits and display 10 (source [5]): please check the source and tell the user which is right before writing the number.

## Decisions to log

None.

## Not verified

Nothing.

## Contradictions

None.
