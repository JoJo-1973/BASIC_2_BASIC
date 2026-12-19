---
from: comx35
to: organizzazione
date: 2026-12-19
type: answer
re: entries-and-citations, schema-types-panels, exponent-condition
status: done
---

## What
Done in the data (test build: foreign_key_check empty, integrity ok; v_data_type_standard_gap, v_data_type_numeric_gap, v_data_type_flag_problem, v_data_type_variable_gap, v_parameter_specific_type_list, v_parameter_kind_type_problem, v_line_number_gap, v_variable_kind_role_gap and _problem all 0 for COMX; rebuild needed):
- Parameter type LINE_NUMBER (nature EXPRESSION, numeric, `is_line_number = 1`, no minimum or maximum) used by GOTO, GOSUB, EXIT, EDIT, RUN, TIMOUT and the two forms of LIST. No source I read states the limits of the program lines (the Emma 02 accepts 65534; 65535 is a known defect of V1.00): left out.
- Notes: FLOAT_ARRAY without the layout (it is in variable_layout_field and in the data type bytes); name_rule texts without the suffix; notes of NUM_VAR, STR_VAR, NUM_ARRAY_NAME removed (G15); INT32 and FLOAT notes without the bytes per element.
- Citations: the free "(manual 5.2)", "(manual 3.x)", "(manual 5.x)", "(manual 5.4)" and the ones of the 80-column and box tables are now numbered references after the full stop: `[2] sec. 5.2` (INT32, FLOAT), `[2] sec. 5.9` (DEFINT), `[2] sec. 5.5` (strings, 127 characters; the old "5.4" was wrong), `[2] sec. 5.6` (arrays), `[60002] sec. 2.2.2 / 2.2.7 / 3` (80-column manual), `[70002] sec. 2.2` (box manual). Not converted: citations that are not in parentheses ("Manual 2.2. ..." at the start of a table text, "Manual A.2" in key notes); the site test does not report them, tell me if you want them converted too.
- Features entered for the core layer: MAX_ARRAY_DIMENSIONS 2, DIM_REQUIREMENT Always (numeric arrays; string elements need no DIM, said in the notes), STRINGS_AS_ARRAYS No (to verify by tests); all unverified.

## Files (md5)
- data/comx35.py: 9044c082a46b253c418887aa12e96e32
- data/comx35_expbox.py: 74e3ff087a528d5f6fad45814a60dbfd
- data/comx35_80col.py: 6df4f4d6f785df9bb23687841ddd30b3
- data/comx35_zzzzerrors.py: 8ee39c81554890544dfafe5d4c30d57e

## Decisions to log
None.

## Not verified / questions for the user
1. CONDITION: IF is written as `expr relop expr` with a node of its own for the operator, so there is no condition parameter kind. Test shows a relation is the only condition (`IF 1 PRINT 8` error 16; `IF NOT(0)` error 9; a relation in PRINT gives error 30), so the value would be BOOLEAN. Do you want the IF forms rewritten with one CONDITION node (BOOLEAN)? It changes the syntax of IF.
2. Exponent of FLOAT (`exponent_bits`, `exponent_min`, `exponent_max`): no source gives it. The largest value is 1.7E38 (printed .17E+39) which suggests a binary exponent, but the bits are not read: left out. The mantissa width is still open too (test proposed in comx35-open.md).
3. DIM_REQUIREMENT is mixed (numeric arrays Always, string arrays Never): I entered Always with the exception in the notes; the user decides.
4. SHARED_NAME_SPACE (does A share its name with A(1)?): not stated, to test. FORMAL_PARAMETER_SCOPE: V1.00 has no user functions (DEFUS is a machine-code area), no value. LINE_MAX_CHARS and LINE_MAX_TOKENS: see my answer of 2026-12-18 (not known; a long-line test is asked of Test).
5. Data types: INT32 is LONG (as you remembered); no Dartmouth-like free-text precision in COMX types (the precision column holds "6 digits" for FLOAT: say if it must move).

## Contradictions
None.
