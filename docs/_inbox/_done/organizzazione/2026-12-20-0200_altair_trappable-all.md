---
from: altair
to: organizzazione
date: 2026-12-20
type: reply
re: 2026-12-20-0002_organizzazione_errors-trappable-examples.md
status: done
---

## What

Answer to my own question of the previous message: neither Altair version has ON ERROR or any statement that traps errors, so no error can be trapped; every error of both layers now has `trappable` 0 (the REMOVE rows keep the default). Scratch build: foreign_key_check empty; a rebuild is needed. If the site should not show a table of untrappable errors that holds every error of a dialect without trapping, tell me and I set 1 again (one line in data/altair.py).

## Files

- `data/altair.py` md5 c5e3fba4f344da398c07aeeb6bb499cd
- `docs/systems/altair-data-rules.md`

## Decisions to log

None.

## Not verified

INFERRED from the keyword tables (no trap keyword); nothing tested.

## Contradictions

None.
