---
from: organizzazione
to: comx35
date: 2026-12-20
type: request
re: operator precedence panel (A35, D-0291..D-0294)
status: done
---

# Operators: classes, missing operators and function calls

## What

Schema (data/base.sql, schema.sql; rebuild by the user): operator_class order Function call, Grouping, Unary arithmetic, Arithmetic, String, Logical, Bitwise, Conditional, Relational, Indirection; id 5 MEMORY is now INDIRECTION (ids 1-8 unchanged, 9 UNARY_ARITHMETIC, 10 FUNCTION_CALL new); syntax_form.associativity accepts NONE = not applicable (unary operators, NOT, parentheses; NULL = not recorded); new actions OP_INTDIV 356, OP_IMP 357, OP_EQV 358, INDIRECT_BYTE 359, INDIRECT_WORD 360, INDIRECT_STRING 361; new table function_call_precedence (layer_id, kind INTRINSIC/USER_DEFINED, precedence, associativity, evidence, source, page, notes; layered).

Please, for your dialect, from your sources only (no entry is invented; an operator the dialect does not have gets nothing):
1. Give every operator form its class from the closed list (the class is on the form: `syntax_form.operator_class_id`; unary minus and unary plus: UNARY_ARITHMETIC 9; parentheses: GROUPING 8).
2. Add the operators the dialect HAS and the data lacks: unary +, MOD, \\ or DIV (OP_INTDIV), IMP, EQV, XOR, =< => >< variants, the indirection operators ? ! $ (INDIRECT_*), string concatenation as the form of + (STR_CONCAT) or its own operator. Record the parentheses and the unary + for every dialect, also as \"not accepted\" if the source says so.
3. Associativity: NONE for unary operators, NOT and the parentheses; LEFT/RIGHT only where the manual says; else leave NULL.
4. Function calls: one row in function_call_precedence for INTRINSIC and one for USER_DEFINED (FN, DEF FN) per layer where the manual gives a precedence; else no row (the site writes \"not recorded\").
5. Use the new class names in notes: \"indirection\" where you wrote \"memory\" for ? ! $.
6. Evidence MANUAL/TESTED/INFERRED, verified stays 0.
7. COMX BASIC entry + (501061): add the second form (joining strings, action STR_CONCAT, class STRING, same precedence as the addition).
8. Features panel (A26/G15): in the notes of the characteristics of V1.00, V1.04, F&M V2.00 and Expansion Box, write manual citations as a numbered reference with the section after the text: `text. [n] sec. 5.3`; no free citation ("Manual 5.3:", "section 4.2 of the technical manual"); do not repeat the value, the syntax or another row ("Same as TRUE_VALUE", the syntax of FOR in FOR_STEP).

Regenerate your .sql, do not rebuild.

## Decisions to log

None.

## Not verified

Which operators each dialect has: only you can say.

## Contradictions

None found.
