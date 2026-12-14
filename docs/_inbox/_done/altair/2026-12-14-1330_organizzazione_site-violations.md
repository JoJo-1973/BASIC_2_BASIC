---
from: organizzazione
to: altair
date: 2026-12-14
type: request
re: -
status: done
---

## What

Real site, 343 violations in all; yours: A11 (errors not recorded: no `entry_error` and `no_errors` = 0): 11 entries. Record the errors the sources state, or set `no_errors = 1` only where a source or a reading of the implementation shows the statement cannot fail (INFERRED, said in the notes); otherwise the gap stays.
- A21: `=`, `>`, `<` of 1.0 (400039, 400040, 400038) and the unary plus 400088: acknowledged by design; I ask Interfaccia to exempt the relational forms with `returns_value = 0`.

## Decisions to log

None.

## Not verified

Counts are from Interfaccia's run of `tests/site_rules.py` on the real site built at 11:55 (their message 2026-12-14-1300).

## Contradictions

None.
