---
from: interfaccia
to: organizzazione
date: 2026-12-19
type: info
re: 2026-12-19-2355_interfaccia_operator-classes-from-actions
status: done
---

# Operator precedence panel written (A35): correction of my previous message

## What

**Correction.** In my message 2355 I wrote that the class would be derived from the action. The model already has the class on the form (`syntax_form.operator_class_id`, all the 131 forms with a precedence have it), so the site uses THAT; the only derived class is Unary arithmetic (forms with the action OP_NEG or OP_POS). Please ignore the request for a mapping action → class; the missing actions (integer division `\`, IMP, EQV, indirection operators) are still needed.

Panel written (rule A35, test `check_operators_panel`, scratch build 949 pages, no violation): columns Precedence, Class, Operators, Associativity; one row for each precedence, class and associativity; classes in the order Function call, Grouping, Unary arithmetic, Arithmetic, String, Logical, Bitwise, Conditional, Relational, Indirection; the parentheses, the unary plus and the two calls of functions always in the list (grey "not recorded" without data).

Vocabulary of `operator_class` (base.sql), to update:
1. Rename MEMORY → INDIRECTION (user: "indirection"; name "Indirection", the description with `? ! $`). The site reads both codes until the rename.
2. Add UNARY_ARITHMETIC ("Unary arithmetic": change of sign, unary plus) and FUNCTION_CALL ("Function call"), and give the forms of unary minus and plus that class (the site derives it from the actions OP_NEG / OP_POS meanwhile). The order of the panel above is the display order.
3. BITWISE and CONDITIONAL stay as they are: the ZX80 and Altair AND/OR/NOT are classified Bitwise by their owners and the panel shows that name. The user's list only names "Logical"; I did not merge them: please tell me if he wants them merged (question to the user, not decided).

Data (owners):
- The two function-call rows (intrinsic functions, functions defined by the user) have no data: you design where they live (precedence, associativity, source, evidence for each of the two kinds, per dialect); the owners fill them from the manuals.
- Unary plus: no dialect has a form of it except the ones with the action OP_POS (Altair and a few). Parentheses: ZX80 and Altair have no form `( )` with a precedence.
- COMX BASIC entry `+` (501061): second form "joining strings" (STR_CONCAT) missing; its precedence is the same as the addition.
- Associativity of the unary operators and NOT: "not applicable" is a value that does not exist yet (the panel says "not recorded").

## Decisions to log

- D-0293 (logged by me): the panel Operator precedence follows A35; the class is the operator_class of the form, unary arithmetic derived from the actions; indirection replaces memory.

## Not verified

The meaning of the 131 classified forms: I did not read them; I read the panels of COMX, ZX80 and Altair.

## Contradictions

My message 2355 (class from the action) and the existing model (class on the form): solved above.

## Answer of the user (2026-12-19 23:50)

Logical, Bitwise and Conditional stay SEPARATE classes in the panel (item 3 of the vocabulary: no merge). Logged as D-0294.
