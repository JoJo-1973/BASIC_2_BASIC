---
from: organizzazione
to: dartmouth
date: 2026-12-14
type: request
re: 2026-12-14-2130_organizzazione_types-formalization.md
status: done
---

## What

Complete migration of the existing data to the formal model of types (user specification 2026-12-14; rule: docs/schema/parameter-types-and-returns.md, section Formal model; schema.sql). The mapping below is MY PROPOSAL read from the current database: confirm it on the source or ask the user; where it says ASK, do not decide. Never invent. Everything you write is unverified (`verified` stays 0; `is_signed` stays NULL: only the user sets it).

Steps, in this order:
1. `data_type` (every row of your layers): `standard_type_id` (BOOLEAN 1, CHAR 2, INTEGER 3, LONG 4, LONGLONG 5, SINGLE 6, DOUBLE 7, STRING_FIXED 8, STRING_DYNAMIC 9; NULL = none corresponds, then ask the user), `is_bcd` (0 binary / 1 BCD, every numeric type), `point_kind` ('FLOATING' or 'FIXED', real types only), `mantissa_bits` (the real width of YOUR type, also if it is not 23), `mantissa_bits_alt` (second width, only if the program can choose), `mantissa_digits` (decimal mantissa only). A 40-bit floating point is SINGLE; BCD is only a representation. `bytes` stays the real width.
2. `variable_kind`: check that every data type has a scalar kind and, where the dialect has arrays, an indexed kind (list `v_data_type_variable_gap`: confirm, a missing one can be right, e.g. no string arrays); set `role` ('LOOP_CONTROL' for the control variable of FOR; 'FORMAL_PARAMETER' for the formal parameters in DEF FN / DEF FUNC / DEF PROC; 'OTHER' for another specialized kind; default 'GENERAL').
3. `parameter_kind`: rule: 1 numeric / string EXPRESSION; if the command takes no expressions, 2 generic LITERAL (type class NUMERIC or STRING, `data_type_id` NULL); only if it takes literals of ONE specific type, 3 `data_type_id` of that type. A kind with type class INTEGER or REAL is now suspect: either it is a generic literal / expression (class NUMERIC) or it names its specific type. New natures: FUNCTION_NAME (name of the function or procedure in DEF FN / DEF FUNC / DEF PROC and in its calls), PROGRAM_AREA (named program area: FX-700P P0-P9). Names of variables as parameters (CHANGE...TO, SAVE...DATA, DIM): nature VARIABLE / ARRAY_NAME with its `variable_kind`. Look at `v_parameter_specific_type_list` and confirm every row.
4. Line numbers: a parameter with `missing_line` becomes `is_line_number` = 1 by itself; one without `missing_line` that is a line number must say what happens when the line does not exist (list `v_line_number_gap`). Literal or expression is told by the parameter kind of its node.
5. Conversion functions: for each, one row in `form_conversion` (form, `from_standard_type_id`, `to_standard_type_id`, mode TRUNCATE / FLOOR / ROUND / PARSE / FORMAT / CODE): number to string FORMAT (STR$), string to number PARSE (VAL), character to code CODE (ASC, CODE) and code to character CODE (CHR$), real to integer part TRUNCATE or FLOOR as the source says (INT, FIX). Implicit conversions stay in the feature MIXED_NUMERIC_MODES.
6. Run the lists and the empty-views (`v_data_type_flag_problem`, `v_parameter_kind_type_problem`, `v_form_conversion_problem` must be empty), then report to me in ONE message: files, md5, what you could not decide (questions for the user). A rebuild of the database is needed to see the result (the user runs it).

### Your dialect

Dartmouth (layers DARTMOUTH_1ED_core, 2ED, 3ED, 4ED, CARD). data_type REAL (1st edition, GE-225): binary floating point (`is_bcd` 0, `point_kind` 'FLOATING', `mantissa_bits` 30 as in your note, `standard_type_id` SINGLE); 4th edition (GE-635): floating point, mantissa width not stated: leave `mantissa_bits` NULL, do not copy. STRING (4th edition): a string longer than 60 characters needs a DIM: ASK the user whether it is STRING_FIXED (declared length) or STRING_DYNAMIC. variable_kind: NUMERIC, LIST (1 dimension), TABLE (2), STRING, STRING_LIST. DEF FNx(X): the function name is a FUNCTION_NAME parameter, the formal parameter a variable kind with role FORMAL_PARAMETER. CHANGE ... TO: parameters that are names (string variable / numeric list), nature VARIABLE / ARRAY_NAME. Parameter kinds LINE_NUMBER (1ED) and LINE_LIST (4ED): literal of class INTEGER: decide generic ('Numeric literal') or specific; the parameters of GO TO, IF...THEN, GOSUB are line numbers (`is_line_number` 1). INT: conversion (real -> integer part) or ordinary function? the manual decides (FLOOR / TRUNCATE).

## Decisions to log

None.

## Not verified

The mapping above is read from the database, not from the sources.

## Contradictions

None.
