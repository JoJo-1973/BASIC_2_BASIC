---
from: organizzazione
to: documentazione
date: 2026-12-19
type: info
re: -
status: done
---

## What

Dispatched to the owner chats: User instruction 2026-12-19 15:26 (Interfaccia): the entries (forms, parameters, return types, syntax) refer to the three tables of the dialect: Data types, Variable types, Parameter types, as in docs/schema/parameter-types-and-returns.md and docs/rules/types-filling-order.md. 1) every parameter takes its type from the Parameter types of the dialect: numeric / string expression first; if the statement takes no expressions, the generic literal; only if it takes no generic literal, the specific one; 2) a parameter that needs the NAME of a variable (CHANGE...TO, SAVE...DATA) has a variable type with the variable kind; 3) specialised types: line number (literal or expression, with limits), condition, statement, function name, program area, free text; 4) the returned type of a function is a standard type of your Data types; the conversions say the standard types they convert; 5) no invented case: ask the user. You also correct every discrepancy that the lists show (v_data_type_standard_gap, v_parameter_specific_type_list, v_line_number_gap...). Notes follow G15 (no redundancy) and A26. SECOND RULE (user 15:31): a manual is a numbered source, never free text: `text. [1] sec. 5.2` (pages `[1] pp. 1-2`), after the full stop; free forms like "(manual 5.2)" are reported by tests/site_rules.py; convert them in your data and add the manual to the sources of the machine if missing (the COMX FLOAT and INT32 notes are the first cases).

## Decisions to log

- 2026-12-19: entries refer to the three type tables; a manual is cited as a numbered source with the section (Interfaccia, user 15:26-15:31).

## Not verified

Nothing.

## Contradictions

None.
