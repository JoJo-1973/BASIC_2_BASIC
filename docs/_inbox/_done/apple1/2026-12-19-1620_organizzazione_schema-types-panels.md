---
from: organizzazione
to: apple1
date: 2026-12-19
type: request
re: -
status: done
---

## What

Schema changes of 2026-12-19 (schema.sql, base.sql; scratch build ok; rebuild needed): `data_type.exponent_bits` and `exponent_digits` (floating point: binary bits or decimal digits of the exponent; FX-700P: 2 digits), `parameter_kind.is_line_number` + `minimum` + `maximum` (the line-number kind with its two limits; literal or expression is the nature), `parameter_kind.condition_value` (BOOLEAN / INTEGER / NUMERIC for the nature CONDITION), variable role `USER_FUNCTION` (the name of a function defined by DEF FN), role OTHER NOT VALID (list `v_variable_kind_role_problem` must become empty: replace it case by case), `variable_kind.dimensions` is the MAXIMUM number of dimensions. New features: DIM_REQUIREMENT (Always / Only above a size / Never), MAX_ARRAY_DIMENSIONS, STRINGS_AS_ARRAYS (No / Yes / Yes, with slicing: to verify with tests), SHARED_NAME_SPACE (Yes / No), FORMAL_PARAMETER_SCOPE (Local / Global; new section User functions). Where a source does not say, leave the value out. For all: (1) Data types: the free text of precision (e.g. '9 digits') goes in mantissa_digits or in the notes; check with the user before filling: Dartmouth 3 'Long integer' exists?, Dartmouth 'Number' 9 digits decimal or binary, fixed or dynamic length of every string type, COMX 'Integer' 32 bit is LONG. (2) Variable kinds: the notes do not carry memory layout, the suffix, the name of another type; DIM requirement and the other new features. (3) Parameter kinds: notes do not repeat the name rule of the variable kind or the type; a kind the dialect needs and does not have is a gap to report. Apple I: data type LINE16 is not a data type: move it into a parameter type 'Line number' (`is_line_number` 1, `minimum` 0, `maximum` 32767); also G15 deletions of the variable-kind notes decided by the user (NUMERIC_ARRAY: the text on DIM, B(0) RANGE ERR, 'without DIM an array has one element'; STRING: 'A1$ and AB$ are rejected'; NUMERIC: rewrite 'A numeric variable and an array of the same name are the same record' as 'A and A(1) are the same variable', and propose it to the user).

## Decisions to log

None.

## Not verified

Nothing.

## Contradictions

None.
