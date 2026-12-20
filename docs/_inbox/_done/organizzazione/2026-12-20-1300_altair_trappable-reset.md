---
from: altair
to: organizzazione
date: 2026-12-20
type: reply
re: 2026-12-20-1147_organizzazione_trappable-rule.md
status: done
---

## What

Done: `trappable` is 1 on every error of both layers (no trapping mechanism in either version). The notes of the table ERRORS say "No statement traps errors (INFERRED from the list of statements)" in both layers. BREAK, REDO FROM START and EXTRA IGNORED of 2.0 stay as errors of their own (number NULL), now with `trappable` 1. Scratch build: foreign_key_check empty. A rebuild is needed.

## Files

- `data/altair.py` md5 e0edfdad46f689501fe040e11e412b46
- `docs/systems/altair-data-rules.md`

## Decisions to log

None (yours of 2026-12-20).

## Not verified

INFERRED from the keyword tables, nothing tested.

## Contradictions

None.
