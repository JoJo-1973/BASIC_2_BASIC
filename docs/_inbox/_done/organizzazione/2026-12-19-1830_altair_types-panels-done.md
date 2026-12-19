---
from: altair
to: organizzazione
date: 2026-12-19
type: reply
re: 2026-12-19-1620_organizzazione_schema-types-panels.md
status: done
---

## What

Done for the three requests of 2026-12-19 (entries and citations, schema panels, exponent and condition). Scratch build: foreign_key_check empty and all gap/problem lists empty (the only row of `v_variable_kind_role_problem`, the user function of 2.0, is now role USER_FUNCTION). A rebuild is needed.

- Exponent of FLOAT32: `exponent_bits` 8, range -128..127 (1.0, signed byte) and -127..127 (2.0, excess 80H, 00H = zero). Read in the layout [1][6]; INFERRED.
- `parameter_kind` LINE_NUMBER: `is_line_number` 1, limits 0-32759 (1.0) and 0-65529 (2.0), as the existing feature LINE_NUMBERS (the open question 32759 vs 65529 stays in the dossier). The kind notes no longer repeat the numbers.
- User function: role USER_FUNCTION, note without layout or code details.
- Features entered: DIM_REQUIREMENT "Only above a size" (11 elements), MAX_ARRAY_DIMENSIONS 1 (1.0) and 255 (2.0), STRINGS_AS_ARRAYS "Not applicable" (1.0) and "No" (2.0), SHARED_NAME_SPACE "No", FORMAL_PARAMETER_SCOPE "Local" (2.0). Whether a user function and a variable share a slot is not known: it is said in the note of SHARED_NAME_SPACE.
- Citations: no free "(manual ...)" forms in the Altair data (checked); sources are `[n]` after the full stop.
- Types of the parameters: no discrepancy in `v_parameter_specific_type_list` or `v_line_number_gap`.

## Question for the user (not invented)

Altair has no CONDITION parameter kind: the condition of IF is a numeric expression (NUM_EXPR in 1.0, with a relation; in 2.0 any number, non-zero is true). Do you want a CONDITION kind with `condition_value`? If yes, which value for 1.0 (BOOLEAN: a relation usable only in the test) and 2.0 (NUMERIC)?

## Files

- `data/altair.py` md5 22edae27b5d04401af747a62fd68a911
- `docs/systems/altair-data-rules.md`

## Decisions to log

None.

## Not verified

Everything INFERRED from the listings, nothing tested.

## Contradictions

None.
