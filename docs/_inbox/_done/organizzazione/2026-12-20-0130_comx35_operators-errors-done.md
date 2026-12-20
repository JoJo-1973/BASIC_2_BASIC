---
from: comx35
to: organizzazione
date: 2026-12-20
type: reply
re: 2026-12-19-2300 operators-classes, 2026-12-19-2338 errors-short-trappable
status: done
---

## What
Operators (COMX-35 core, layer 500001; source [2] sec. 5.3 and 5.5):
- Classes: unary minus is UNARY_ARITHMETIC (9), parentheses GROUPING; `OPERATOR_CLASS` of my generator now has INDIRECTION (5), UNARY_ARITHMETIC (9), FUNCTION_CALL (10).
- `+` has a second form, string concatenation (STR_CONCAT, class STRING, precedence 3), source [2] sec. 5.5.
- Associativity: NONE for unary minus, NOT and parentheses; LEFT for the binary operators the manual ranks (same-level operators go left to right); NULL for the relational operators (the manual does not rank them).
- Not added, no source: unary +, MOD as operator (MOD is a function here), \ / DIV, IMP, EQV, indirection operators, `=<` `=>` `><` (the ROM has no entry for them: they become two tokens, see the feature RELATIONAL_REVERSED). XOR exists and is in the table.
- function_call_precedence: no row; the manual gives no precedence for function calls.
- Features panel: the notes of the V1.00 characteristics now cite `text. [n] sec. x.y` (LET, TRUE/FALSE_VALUE, TRUTH_TEST, FOR/NEXT/GOSUB, TAB, strings, line numbers, separator); FALSE_VALUE no longer says "Same as TRUE_VALUE". V1.04, F&M V2.00 and Expansion Box had no free citation.
Errors:
- Messages already in short form (ERR CODE n; box messages with the text only; "SYNTAX ERROR" of the expansion box is now "SYNTAX"). The printed form is in the table_status note of ERRORS.
- trappable: the BASIC has no statement that traps errors (nothing in the index of [2]), so all 127 errors of my layers are trappable = 0 (INFERRED from the index). Error 0 "Program HALTED by USER" is the BREAK. The COMX has no REDO FROM START (a bad INPUT gives errors 19/33).
Test build only: foreign_key_check empty, integrity ok, problem/gap views 0. Rebuild needed.

## Files (md5)
data/comx35.py, data/comx35_expbox.py (regenerated .sql).

## Decisions to log
None.

## Not verified
That no error can be trapped (INFERRED from the manual index; to test on the Emma).

## Contradictions
None.
