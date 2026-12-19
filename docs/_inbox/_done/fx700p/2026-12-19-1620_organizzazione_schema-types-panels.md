---
from: organizzazione
to: fx700p
date: 2026-12-19
type: request
re: -
status: done
---

## What

Schema changes of 2026-12-19 (schema.sql, base.sql; scratch build ok; rebuild needed): `data_type.exponent_bits` and `exponent_digits` (floating point: binary bits or decimal digits of the exponent; FX-700P: 2 digits), `parameter_kind.is_line_number` + `minimum` + `maximum` (the line-number kind with its two limits; literal or expression is the nature), `parameter_kind.condition_value` (BOOLEAN / INTEGER / NUMERIC for the nature CONDITION), variable role `USER_FUNCTION` (the name of a function defined by DEF FN), role OTHER NOT VALID (list `v_variable_kind_role_problem` must become empty: replace it case by case), `variable_kind.dimensions` is the MAXIMUM number of dimensions. New features: DIM_REQUIREMENT (Always / Only above a size / Never), MAX_ARRAY_DIMENSIONS, STRINGS_AS_ARRAYS (No / Yes / Yes, with slicing: to verify with tests), SHARED_NAME_SPACE (Yes / No), FORMAL_PARAMETER_SCOPE (Local / Global; new section User functions). Where a source does not say, leave the value out. For all: (1) Data types: the free text of precision (e.g. '9 digits') goes in mantissa_digits or in the notes; check with the user before filling: Dartmouth 3 'Long integer' exists?, Dartmouth 'Number' 9 digits decimal or binary, fixed or dynamic length of every string type, COMX 'Integer' 32 bit is LONG. (2) Variable kinds: the notes do not carry memory layout, the suffix, the name of another type; DIM requirement and the other new features. (3) Parameter kinds: notes do not repeat the name rule of the variable kind or the type; a kind the dialect needs and does not have is a gap to report. FX-700P: EXCLUSIVE_STRING: role GENERAL; the string of 30 characters becomes its own data type (standard type string, max length 30) next to the one of 7; its name is `$` alone, name length 1, the note 'MID works on it only'; the sharing of memory (A$ uses the memory of A; A(1) is B; K$(0)-K$(9) are K-T) goes in the notes with the feature SHARED_NAME_SPACE; the error number does not go in the notes; exponent: 2 decimal digits (`exponent_digits` 2).

## Decisions to log

None.

## Not verified

Nothing.

## Contradictions

None.
