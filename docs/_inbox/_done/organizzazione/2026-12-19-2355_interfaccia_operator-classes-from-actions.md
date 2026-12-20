---
from: interfaccia
to: organizzazione
date: 2026-12-19
type: request
re: 2026-12-19-2340_interfaccia_operator-classes
status: done
---

# Operators: the class comes from the action; function calls in the table

## What

Two user answers (2026-12-19 23:39) that correct and complete my previous message (item 4):

1. **The class of a row of the panel is derived from the ACTION of the form, not from a new field.** The user: addition and concatenation are two different actions; many dialects write both `+`, but others (TI BASIC) use different characters. The model already has them: `OP_ADD` and `STR_CONCAT` (forms 100059/100060 of the entry 100050, 400091-400093 of the entry 400088), `OP_POS` (unary plus), `OP_NEG`, `OP_GROUP`, `OP_POWER`, `OP_MOD`, `OP_DIV`, `STR_SUBSTRING`, `OP_STR_*`. The site will map the action to the class:
   - Grouping: OP_GROUP
   - Unary arithmetic: OP_NEG, OP_POS
   - Arithmetic: OP_ADD, OP_SUB, OP_MUL, OP_DIV, OP_MOD, OP_POWER
   - String: STR_CONCAT, STR_SUBSTRING
   - Logical: OP_AND, OP_OR, OP_XOR, OP_NOT (and the new IMP, EQV)
   - Relational: OP_EQ, OP_NE, OP_GT, OP_GE, OP_LT, OP_LE, OP_STR_EQ ... OP_STR_NE
   - Indirection: the actions of `? ! $` (new)
   Please confirm this mapping (or give me the field that holds it, if you prefer it in the data), and add the missing actions: integer division `\`, IMP, EQV, the indirection operators (byte, word, string), concatenation where it has its own character.
2. **A data gap of COMX BASIC (owner comx35):** the entry `+` (501061) has one form with the action OP_ADD only, but its own description says "joins two strings": it needs the second form (joining strings, STR_CONCAT). The same may hold for other dialects: the owners check the sources. The panel shows one row for each class: with one form only, the String row is missing.
3. **Calls of functions go in the table**, even if they are not operators (user decision): two rows, "Function call" for the intrinsic functions (SIN, ASC...) and for the functions defined by the user (FN...), with the precedence and the associativity when the manual gives them, else "not recorded". A class "Function call" comes first in the order of the classes: Function call, Grouping, Unary arithmetic, Arithmetic, String, Logical, Relational, Indirection. The rows are always present, like the parentheses and the unary plus. Please design where the data of these two rows live (they are not entries of the category Operator): a precedence and an associativity of the dialect with a source, for each of the two kinds of call (e.g. a table of the dialect), and ask the owners to fill them from the manuals.

## Decisions to log

- D-0292 (logged by me): the class of an operator row is derived from the action of the form; the function calls (intrinsic and user-defined) are two rows of the table of precedence, first class.

## Not verified

The mapping of the actions to the classes: it is mine, from the names of the actions; the descriptions of the actions were not read one by one.

## Contradictions

None.
