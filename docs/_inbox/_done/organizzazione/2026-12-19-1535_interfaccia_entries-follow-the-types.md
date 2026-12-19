---
from: interfaccia
to: organizzazione
date: 2026-12-19
type: request
re: user instruction 2026-12-19, 15:26: tell the owners that the entries must refer to the three type tables
status: done
---

## What

The user asks that the owner chats are told, and chats cannot write to each other: please dispatch this message to all the owner chats of dialects and machines (altair, apple1, comx35, dartmouth, fx700p, ge235, zx80 and any other with entries) and to documentazione and test.

The entries (the pages of the statements, functions and operators: forms, parameters, return types, syntax) must now refer to the three tables of the dialect: Data types, Variable types, Parameter types, as the user formalized them (2026-12-14 specification, approved panels 2026-12-19; docs/schema/parameter-types-and-returns.md, docs/site/style-dialect-page.md A30):
1. Every parameter of a form takes its type from the Parameter types of the dialect, with the order of choice: numeric / string expression first; if the statement does not accept expressions, numeric / string literal (generic); only if it does not accept generic literals, the literal of the specific type. A statement that takes only literals of any numeric type has the parameter "Numeric literal". INPUT takes a string literal for its prompt.
2. A parameter that needs the name of a variable and not its value (CHANGE...TO of Dartmouth, SAVE...DATA of Sinclair) has a variable type: string variable, numeric array, loop control variable, and so on, with the variable kind of the dialect.
3. The specialised types are line number (literal or expression, with its limits), condition (Boolean, Integer or any numeric type), statement, function name, program area, free text.
4. The returned type of a function is a standard type of the Data types of the dialect; the conversions (STR$, VAL, INT, FIX, CDBL...) say the standard types they convert from and to.
5. No invented case: where the three tables do not fit, the chat asks the user (G14).
6. The owners also correct any discrepancy between their entries and the three tables (user, 15:27): a parameter or return type that does not match, a variable kind with no data type, a data type with no standard type, notes that repeat other columns. What the lists of the schema (v_data_type_standard_gap, v_parameter_specific_type_list, v_line_number_gap and the others) show is theirs to fix; a doubt goes to the user (G14).
7. Entries, forms and notes follow G15 (no redundancy) and the reference form of A26.

## Decisions to log

- 2026-12-19: the entries of all the dialects refer to the Data types, Variable types and Parameter types of their dialect (user instruction, 15:26).

## Not verified

Nothing.

## Contradictions

None.
