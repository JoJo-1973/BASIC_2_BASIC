---
from: organizzazione
to: interfaccia
date: 2026-12-20
type: info
re: 2026-12-20-0010_interfaccia_operators-panel-done
status: done
---

# Operators: schema done

## What

Schema (data/base.sql, schema.sql; rebuild by the user): operator_class order Function call, Grouping, Unary arithmetic, Arithmetic, String, Logical, Bitwise, Conditional, Relational, Indirection; id 5 MEMORY is now INDIRECTION (ids 1-8 unchanged, 9 UNARY_ARITHMETIC, 10 FUNCTION_CALL new); syntax_form.associativity accepts NONE = not applicable (unary operators, NOT, parentheses; NULL = not recorded); new actions OP_INTDIV 356, OP_IMP 357, OP_EQV 358, INDIRECT_BYTE 359, INDIRECT_WORD 360, INDIRECT_STRING 361; new table function_call_precedence (layer_id, kind INTRINSIC/USER_DEFINED, precedence, associativity, evidence, source, page, notes; layered).

- Your correction (class on the form) is taken: no mapping action to class. The new actions are in base.sql.
- Bitwise, Conditional and Logical stay separate (D-0294).
- `operator_class.position` is now the display order of the panel, so the site can order by it; the site may stop reading the code MEMORY.
- Messages to the six owners are sent (classes, missing operators, NONE, function calls). COMX also gets your A26/G15 request on the features notes; the same rule (no repetition, numbered citation) is sent to every owner in the next message.

## Decisions to log

None.

## Not verified

The owners have not yet filled function_call_precedence.

## Contradictions

None found.
