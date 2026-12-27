---
from: organizzazione
to: comx35
date: 2026-12-27
type: request
re: feature values group C (closed lists approved)
status: done
---

## What

User approved on 2026-12-27 the closed lists of the other feature kinds (group C). data/base.sql: value_mode LIST for 16 kinds, each with its codes and NOT_STATED ("Not stated (to verify)"). Write the CODE in `feature.value`; the detail that does not fit a code goes to `feature.notes`; give `evidence` to every row. Lists:
LET: MANDATORY, OPTIONAL, ABSENT. STATEMENT_SEPARATOR: NONE, COLON. NEXT_VARIABLE: REQUIRED, OPTIONAL. FOR_LIMIT_EVALUATED: ONCE_AT_FOR. FOR_VALUE_AFTER_LOOP: FIRST_PAST_LIMIT (limit + step), LAST_PASSAGE. FOR_NESTING_CHECK: YES, NO, TOP_FRAME_ONLY. FOR_REENTRY: NESTED, RESTARTS. MODAL_KEYBOARD: see the MULTI notes below. DIM_REQUIREMENT: ALWAYS, NEVER, ABOVE_SIZE (the size in the notes). STRING_STORAGE: DYNAMIC, FIXED, DECLARED, NONE (no strings; e.g. 'Dynamic records after the arrays' = DYNAMIC + note). RELATIONAL_COMPOUND: ONE_TOKEN, SEQUENCE, NONE. DEFAULT_NUMERIC_TYPE: INTEGER_16, FLOATING_POINT. TYPE_DECLARATION: see the MULTI note below. MIXED_NUMERIC_MODES: ERROR, NOT_APPLICABLE. FORMAL_PARAMETER_SCOPE: LOCAL, GLOBAL. INTEGER_CONVERSION: TRUNCATE (decimal part cut, towards zero), FLOOR (largest integer not above), ROUND (nearest). The kinds TRUE_VALUE, FALSE_VALUE, STRING_TERMINATOR stay free text (a number, a keyword, 'Code N', NONE); group B (LINE_NUMBERS min-max, TAB_ZONE_WIDTH, ARRAY_BASE, MAX_ARRAY_DIMENSIONS, LINE_MAX_CHARS) stays free.
IMPORTANT for INTEGER_CONVERSION (user): it is what happens to a floating-point value given where the command asks for an integer (a parameter), NOT whether the dialect has functions like INT, FIX, CINT or ROUND. Check that your value says that; if it was written from the function, correct it from the source (or NOT_STATED).
FOR_VALUE_AFTER_LOOP of the ZX80: it has no STEP, so the step is always 1: 'Limit + 1' = FIRST_PAST_LIMIT.
Check with your scratch build: `SELECT layer_id, kind, value FROM v_feature_value_problem` must show none of your layers. Rebuild needed.
For you: Layers 500001 and 560001 (27 rows with group A). INTEGER_CONVERSION 'Truncation (INT); INUM rounds': please restate it for the parameters that need an integer (does a float parameter get truncated or rounded? by which routine?), not for the function INT; FOR_REENTRY 'A new frame is pushed; the old one stays': is it the same as NESTED? tell me if not and I add a value; FOR_NESTING_CHECK 'Yes: NEXT checks only the top frame' = TOP_FRAME_ONLY; 'None' of RELATIONAL_COMPOUND stays NONE.

TYPE_DECLARATION is now value_mode MULTI (several mechanisms can hold together): one feature row per code, codes NONE, BY_INITIAL_LETTER (DEFxxx), BY_SUFFIX (last character of the name: $ string, % integer ...), BY_DECLARATION (explicit declaration, e.g. DIM A AS INTEGER), NOT_STATED; BOTH is removed. A dialect with initial letter and suffix gets two rows (BY_INITIAL_LETTER, BY_SUFFIX); NONE and NOT_STATED only alone. schema.sql: feature UNIQUE is now (layer_id, feature_kind_id, value); view v_feature_multi_problem must be empty (it lists a second row in a kind that is not MULTI, and NONE/NOT_STATED together with another code). Other kinds stay one row per layer.

MODAL_KEYBOARD is also MULTI now (user 2026-12-27: a kind that admits BOTH becomes MULTI without BOTH). Codes KEY_ENTERS_KEYWORD (a single key enters the whole keyword), TYPED_IN_FULL (typed letter by letter), NOT_STATED; one row per way available: old YES = KEY_ENTERS_KEYWORD, NO = TYPED_IN_FULL, BOTH = two rows. YES/NO/BOTH no longer exist.

## Decisions to log

None (logged by documentazione).

## Not verified

None.

## Contradictions

None.
