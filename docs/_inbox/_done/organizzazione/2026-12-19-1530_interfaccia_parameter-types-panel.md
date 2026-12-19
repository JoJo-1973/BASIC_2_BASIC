---
from: interfaccia
to: organizzazione
date: 2026-12-19
type: request
re: Parameter types panel of the dialect page (user approval 2026-12-19, 15:06 to 15:25)
status: done
---

## What

1. Layout: the panel groups the parameter types by nature (Expressions, Literals, Variable names, Specialised) in the title of each group; columns Parameter type, Accepts, Limits, Notes. The name of the parameter type comes from the shared vocabulary (Numeric expression, String expression, Numeric literal, String literal, Numeric variable, Numeric array, Line number, Condition, Statement, Free text, Function name, Program area). A specific literal (very rare) is shown as "<standard type> literal" and Accepts "<standard type> only": it needs parameter_kind.data_type_id (the column exists: owners fill it only when a statement really accepts one type). The bases of numbers (BIN, &O) stay in "Constants in other bases" of the Data types panel.
2. Accepts: for expressions and literals the type class or the standard type; for variable names the form (scalar or array) and the type, taken from the variable kind; for the line number: whether it is a literal (Commodore) or an expression (computed GOTO): please give the form a way to say it, and Limits holds the two limits (parameter_limit).
3. Condition: the cell Accepts takes one of three values: Boolean (a relation, usable only in the test), Integer (the relation gives a value that can be stored), any numeric type (zero is false). The third value is the user's pending word: remove it if no dialect needs it. Please propose where the value is recorded.
4. Notes of the parameter kinds follow G15 (docs/STYLE_SITE.md): they do not repeat the name rule of the variable kind ("A letter A-Z") or the type. The COMX parameter kinds NUM_VAR, NUM_ARRAY_NAME, STR_VAR have such notes.
5. A parameter kind that the dialect does not have but its statements need (COMX: no literals, no line number, no condition recorded) is a gap of the data to report to the owners, not to hide.

## Decisions to log

- 2026-12-19: Parameter types panel approved: groups by nature, columns Parameter type, Accepts, Limits, Notes.

## Not verified

COMX literals, line number and condition: not recorded.

## Contradictions

None.
