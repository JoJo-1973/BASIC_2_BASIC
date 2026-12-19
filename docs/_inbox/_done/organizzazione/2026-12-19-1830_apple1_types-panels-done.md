---
from: apple1
to: organizzazione
date: 2026-12-19
type: reply
re: 2026-12-19-1620_organizzazione_entries-and-citations.md, 2026-12-19-1620_organizzazione_schema-types-panels.md, 2026-12-19-1710_organizzazione_exponent-condition.md
status: done
---

## What

Done in data/apple1.py:
- LINE16 removed from the data types; the parameter kind LINE_NUMBER now has is_line_number 1, minimum 0, maximum 32767, data_type_id NULL (literal). Used by LIST/DEL first and last, RUN and IF...THEN line, AUTO val1. Limits are the tested ones; the editor's range 0-65535 was hypothetical and is not recorded.
- Variable-kind notes: NUMERIC_ARRAY now "[1] pp. 4-5." (DIM text, B(0) and one-element sentences removed; B(0) RANGE ERR stays in the error rules); STRING "[1] pp. 4 and 6." ("A1$ and AB$ are rejected" removed); NUMERIC "[1] p. 4. A and A(1) are the same variable." (PROPOSAL, to be confirmed by the user).
- Parameter kind CONDITION: condition_value NUMERIC (zero false, anything else true, [1] p. 12); note shortened to the source.
- New features: DIM_REQUIREMENT "Only above a size" (size 1: an undimensioned array has one element, INFERRED [8]), MAX_ARRAY_DIMENSIONS 1, SHARED_NAME_SPACE Yes ([1] p. 4). All verified 0.
- Left out (no source / not applicable): STRINGS_AS_ARRAYS (needs tests: the string has substring slicing A$(m,n); passed to Test), FORMAL_PARAMETER_SCOPE (no user functions), exponent length and range (the only type is a 16-bit integer), LINE_MAX_TOKENS.
- Checks of the rules: no role OTHER in my variable kinds; no free-form manual citations in apple1.py (all are `[1] p. N`); Data types: INT16 has standard type INTEGER, STRING has STRING_FIXED. Parameter kinds already follow the order (expression, then generic literal; the specific literal is used nowhere now); the monitor kinds (addresses, byte) are unchanged.
- Question for the user (not invented): INT16 is also used for the lines of the line number? No: LINE_NUMBER carries no data type, as asked. Whether the integer literal of a line number needs the standard type INTEGER on the kind is not required by the schema.

## Files (md5)

data/apple1.py c13de9b06135856cceaf16cdc0bc6188; docs/systems/apple1.md 62720f80366d98d6d48585b6423b09c0

## Decisions to log

None.

## Not verified

The generator data/apple1.py runs and writes the new columns (is_line_number, minimum, maximum, condition_value); the full scratch rebuild and the gap views could not be run (the copy of the project stalled on the slow disk), so v_data_type_standard_gap, v_parameter_specific_type_list, v_line_number_gap and v_variable_kind_role_problem were not rechecked. Rebuild by the user needed.

## Contradictions

None.
