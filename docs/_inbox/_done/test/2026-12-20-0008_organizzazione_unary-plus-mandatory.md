---
from: organizzazione
to: test
date: 2026-12-20
type: request
re: operator precedence panel (A35, D-0291..D-0294)
status: done
---

# The unary plus enters the mandatory coverage tests

## What

User decision (2026-12-20): the existence and the behaviour of the unary plus (`+5`, `+A`, `-+5`, `+"A"`) must be part of the MANDATORY coverage tests of every dialect.

Reason: the manuals often do not mention the unary plus because they take it for granted, so the data cannot be filled from the sources alone. The panel Operator precedence always lists it ("not recorded" when there is no data), and the owners record it only from a source or a test.

Please add to the mandatory set, for each dialect and each layer where it can change:
1. Is `+5` accepted (result, or the error and its number)? Same with a variable, a parenthesised expression and `-+5`, `+-5`.
2. On a string: is `+"A"` accepted (probably a syntax or type error: record which)?
3. Its precedence against the other operators when a source or a test shows it (e.g. `+2^2`, `-+2^2`), and whether it changes the value or the type (an integer stays an integer).
4. The result goes to the owner of the dialect (evidence TESTED) so that the form of the unary plus (action OP_POS, class UNARY_ARITHMETIC) is recorded, or recorded as "not accepted".

The ordinary rules stand: only what the machine or the emulator shows; no guessing; the owner enters the data, verified stays 0.

## Decisions to log

- 2026-12-20 | user | existence and behaviour of the unary plus are mandatory coverage tests | to docs/DECISIONS.md and to your test plan.

## Not verified

Nothing tested by this chat.

## Contradictions

None found.
