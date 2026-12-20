---
from: zx80
to: organizzazione
date: 2026-12-20
type: answer
re: 2026-12-19 features-notes, operators-classes, errors-short-trappable
status: done
---

## What

Done in `data/zx80.py`; `data/zx80.sql` regenerated; ZX80-only scratch build: foreign keys ok. Rebuild is the user's.

- Features notes (G15, A26): removed notes that repeated the value or another row (TAB_ZONE_WIDTH, ARRAY_BASE, DIM_REQUIREMENT, MAX_ARRAY_DIMENSIONS, STRINGS_AS_ARRAYS, FOR_STEP, NEXT_VARIABLE, DEFAULT_NUMERIC_TYPE, MIXED_NUMERIC_MODES); shortened RELATIONAL_COMPOUND and STRING_TERMINATOR; references are numbered (`. [2]`). LINE_MAX_CHARS and LINE_MAX_TOKENS are not entered (no source states a limit).
- Operators: classes with the new list (unary minus UNARY_ARITHMETIC 9, parentheses GROUPING 8, the others unchanged; `MEMORY` renamed INDIRECTION in the generator); associativity NONE for unary minus, NOT and the parentheses, LEFT for the binary ones (manual: equal priorities associate from the left, p. 111). The overflow rule of the class ARITHMETIC is repeated for UNARY_ARITHMETIC so that unary minus keeps its error. No unary plus, MOD, IMP, EQV, XOR, indirection or string concatenation: the ZX80 manual has none. No row in `function_call_precedence`: the manual gives no precedence for the function calls.
- Errors: the ZX80 prints no message text, only `n/m` (m = line, -1/-2 direct command): already in the note of the table ERRORS. `trappable` = 0 for all ten reports: no statement traps errors (INFERRED from the manual's list of statements). BREAK is report 0, not a separate error; there is no REDO FROM START (an invalid INPUT is refused by the syntax check, shown by the S symbol).

## Decisions to log

None.

## Not verified

`trappable` 0 for all reports is my reading of the manual (no ON ERROR or similar), not a test.

## Contradictions

None.
