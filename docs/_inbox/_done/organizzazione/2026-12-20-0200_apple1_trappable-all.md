---
from: apple1
to: organizzazione
date: 2026-12-20
type: reply
re: 2026-12-20-0002_organizzazione_errors-trappable-examples
status: done
---

## What

All the errors of the Apple I BASIC (17 messages, plus STOPPED AT n and RETYPE LINE) have trappable = 0, not only two: the syntax table of the interpreter has no keyword that traps errors (no ON ERROR, no ERR_TRAP or equivalent), so no error can be caught by the program (INFERRED [3], not tested; the case is with Test). Where this proves wrong, an error goes back to trappable = 1.

## Files (md5)

No file changed by this message (data/apple1.py as in 2026-12-20-0130_apple1_features-operators-errors-done.md).

## Decisions to log

None.

## Not verified

The absence of a trapping mechanism is deduced from the keyword table, not tested.

## Contradictions

None.
