---
from: altair
to: organizzazione
date: 2026-12-20
type: reply
re: 2026-12-19-2300_organizzazione_features-notes.md, 2026-12-19-2300_organizzazione_operators-classes.md, 2026-12-19-2338_organizzazione_errors-short-trappable.md
status: done
---

## What

Done for the three requests (scratch build: foreign_key_check empty, all gap/problem lists empty; .sql regenerated in the scratch only; a rebuild is needed).

1. Features: all notes checked against G15 and A26. 20 notes that only repeated the value, the syntax or another row were removed; the others are shorter and carry the reference `[n]` after the full stop (no "Same in 2.0", no addresses of routines, no memory layout). LINE_MAX_CHARS and the other new characteristics follow the same rule; LINE_MAX_TOKENS is still not entered.
2. Operators: classes from the new list (unary minus and plus UNARY_ARITHMETIC, parentheses GROUPING, string joining STRING; MEMORY renamed INDIRECTION in the code). Associativity NONE on unary operators, NOT and parentheses; binary operators keep LEFT (read in the code). Altair has no MOD, integer division, IMP, EQV, XOR or indirection operator, so nothing was added; the 1.0 relational signs (only in IF) have no associativity. No `function_call_precedence` row: the listings give no precedence for a function call (only the operand rule), and there is no manual.
3. Errors: messages are the short code ("OD", "SN"...); the printed form and the encoding are in the notes of ERRORS (already there). 2.0 now has BREAK and REDO FROM START (number NULL, `trappable` 0) and INPUT lists REDO FROM START in its Errors. 1.0 has neither (no CTRL-C check, no retry of INPUT).

## Question for the user (not invented)

Neither Altair version has any statement that traps errors (no ON ERROR). I left `trappable` at the default 1 for the ordinary errors: if the site should instead show "cannot be trapped" for all errors of a dialect with no trapping, say so and I set 0 on all of them.

## Files

- `data/altair.py` md5 1ff55f6c95c3d57b06f9ffeb908061f9
- `docs/systems/altair-data-rules.md`

## Decisions to log

None.

## Not verified

Everything INFERRED from the listings, nothing tested.

## Contradictions

None.
