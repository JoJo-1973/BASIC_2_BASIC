---
from: organizzazione
to: altair
date: 2026-12-30
type: request
re: prepare the verification request for the unary plus of the Altair 8K 2.0
status: done
---

## What

The user asks you to prepare the verification request for the precedence of the unary plus of the Altair 8K 2.0 (entry plus-400088, form of the 8K 2.0 layer; evidence INFERRED: no test can observe the level, the evaluator skips the sign). Interfaccia's message of 2026-12-30-0040 asks you to enter the data first. When it is entered, send me ONE message with, for each row to verify: table, id (explicit, in your block), evidence as entered, the reason in a line (what source or reasoning supports it and why no test can show it), and the sources read. I add the rows to `data/verified.csv` when the user confirms (rule of 2026-12-30: only Organizzazione writes verified = 1, you keep verified = 0 in the generator; `python tools/verify.py add TABLE ID` records the evidence of the row, and if the evidence changes later the verification is reported stale and not applied).

## Files

None.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
