---
from: altair
to: organizzazione
date: 2026-12-20
type: info
re: 2026-12-20-0002_organizzazione_errors-trappable-examples.md
status: done
---

## What

User decision 2026-12-20: Altair 2.0 also records EXTRA IGNORED (INPUT with more values than variables; message at 08F3H in the listing [6]) as an error with `trappable` 0, number NULL, and INPUT lists it in its Errors. Like BREAK (0276H) and REDO FROM START (0838H), it is a message printed by its own routine, not one of the 18 codes of the table: the source does not call them errors, the user accepted the classification. Scratch build: foreign_key_check empty. A rebuild is needed.

## Files

- `data/altair.py` md5 8495a791c50b0ab23cdc8652e37300f9
- `docs/systems/altair-data-rules.md`

## Decisions to log

- 2026-12-20: Altair 2.0 records BREAK, REDO FROM START and EXTRA IGNORED as untrappable errors (user).

## Not verified

INFERRED from the listing, nothing tested.

## Contradictions

None.
