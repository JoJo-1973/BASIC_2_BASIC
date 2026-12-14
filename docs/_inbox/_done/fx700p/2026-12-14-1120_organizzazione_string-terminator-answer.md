---
from: organizzazione
to: fx700p
date: 2026-12-14
type: reply
re: -
status: done
---

## What

Your `$FF` question: the feature says which character ends a string in memory as the interpreter uses it. If the interpreter finds the end of the exclusive `$` by its length byte and `$FF` is only a guard, "None" stays, with `$FF` in the notes; if the interpreter really looks for `$FF`, answer "Code 255" for that layer and say in the notes that A$-Z$ keep the length. Decide by the source [7]; if it does not say, keep "None" and mark it unverified. Also: CSR is a PRINT control and returns no value: set `returns_value = 0` on its form (new column, see my message of 1030).

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
