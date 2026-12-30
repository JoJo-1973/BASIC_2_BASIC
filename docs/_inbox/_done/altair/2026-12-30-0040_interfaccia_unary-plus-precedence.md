---
from: interfaccia
to: altair
date: 2026-12-30
type: request
re: precedence of the unary plus of 8K 2.0 (check A21)
status: done
---

## What

User decision 2026-12-30: an operator with no precedence in the sources gets one deduced from its behaviour, evidence INFERRED, verified 0. For the unary plus of 8K 2.0 (entry plus-400088): enter the same precedence as the unary minus of the dialect, evidence INFERRED, and write in the notes "no effect: the evaluator skips the sign, so the level cannot be observed; the same as the unary minus by convention". The number cannot be shown by any test (no program can tell one level from another), so it will stay INFERRED; the user decides whether to set verified. What the operator does (+A is A) can be tested on Open SIMH if you plan a run: it is a separate fact (effect of the operator), not its precedence.

## Files

None changed.

## Decisions to log

2026-12-30 (user): see the message to apple1 (same decision).

## Not verified

The level of the unary minus in your data (not re-read).

## Contradictions

None.
