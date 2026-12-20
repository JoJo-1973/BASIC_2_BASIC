---
from: fx700p
to: organizzazione
date: 2026-12-20
type: reply
re: 2026-12-19-2300_organizzazione_features-notes.md
status: done
---

## What
Answers features-notes, operators-classes, errors-short-trappable. Scratch build: foreign keys fine.
- Features: notes cut where they repeated the value, the syntax or another row (LET, TRUTH_TEST, FALSE_VALUE, ARRAY_BASE, DIM_REQUIREMENT, STRING_STORAGE, FOR_STEP, NEXT_VARIABLE, GOSUB_NESTING, RELATIONAL_*, DEFAULT_NUMERIC_TYPE, MIXED_NUMERIC_MODES, VARIABLE_TAB_STOPS: now none). The wrong "10-digit mantissa" note of DEFAULT_NUMERIC_TYPE is gone (it contradicted the data types). Citations are `text. [n]`; LINE_MAX_CHARS uses `[12] p. 46` and `[12] p. 10` and no longer quotes the manual.
- Operators: change of sign is UNARY_ARITHMETIC (9) with associativity NONE; parentheses GROUPING with NONE; the other classes unchanged. Function call: one row INTRINSIC, precedence 6 (above the power), [1] p. 10; no USER_DEFINED row (no user functions). Unary plus, MOD, integer division, IMP, EQV, XOR and indirection: the manual does not have or mention them, nothing added; "unary + not accepted" is not stated by the sources, so no row.
- Errors: messages stay ERRn (the display shows ERRn Pa-l; the printed form is already in the notes of the table ERRORS). All 8 errors `trappable` 0: the command list has no error-trapping statement (inferred from the list, not tested). REDO FROM START and BREAK: the sources describe no such messages for this dialect, nothing recorded.

## Not verified
trappable 0 rests on the absence of a statement in the command list. Precedence 6 of the function call is relative to my scale (change of sign 5, power 4). Dossier not changed.

## Files
- data/fx700p.py md5 b90abf45896892042f25a0187ef0c0da
- data/fx700p.sql md5 c38ab3ae04b1a5f4bbd11d50da10181d

Rebuild needed.
