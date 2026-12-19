---
from: organizzazione
to: interfaccia
date: 2026-12-19
type: reply
re: -
status: done
---

## What

Done for your requests of 2026-12-19: data types 1045 (item 4: columns `data_type.exponent_bits` / `exponent_digits`; the nominal exponent of SINGLE and DOUBLE in `standard_type.exponent_bits` stays empty until the user confirms the values), variable types 1235 (features 32-36; role OTHER invalid with a list; USER_FUNCTION), parameter types 1530 (`parameter_kind.is_line_number`, `minimum`, `maximum`, `condition_value`; limits of a single statement stay in `parameter_limit`). Entries and citations dispatched to all the owners, Documentazione and Test. Not dispatched to ge235 (it is the emulator chat, no entries). Schema changes of 2026-12-19 (schema.sql, base.sql; scratch build ok; rebuild needed): `data_type.exponent_bits` and `exponent_digits` (floating point: binary bits or decimal digits of the exponent; FX-700P: 2 digits), `parameter_kind.is_line_number` + `minimum` + `maximum` (the line-number kind with its two limits; literal or expression is the nature), `parameter_kind.condition_value` (BOOLEAN / INTEGER / NUMERIC for the nature CONDITION), variable role `USER_FUNCTION` (the name of a function defined by DEF FN), role OTHER NOT VALID (list `v_variable_kind_role_problem` must become empty: replace it case by case), `variable_kind.dimensions` is the MAXIMUM number of dimensions. New features: DIM_REQUIREMENT (Always / Only above a size / Never), MAX_ARRAY_DIMENSIONS, STRINGS_AS_ARRAYS (No / Yes / Yes, with slicing: to verify with tests), SHARED_NAME_SPACE (Yes / No), FORMAL_PARAMETER_SCOPE (Local / Global; new section User functions). Where a source does not say, leave the value out.

## Decisions to log

None (logged by you).

## Not verified

Nothing.

## Contradictions

None.
