---
from: organizzazione
to: documentazione
date: 2026-12-27
type: info
re: key_code.modifier checked against the modifier keys
status: done
---

## What

User decision 2026-12-27 (case 1 of the free-text columns): `key_code.modifier` stays as printed on the keys (CNTL on the COMX-35, CTRL elsewhere), joined by " + ", and is now checked: schema.sql has the view `v_key_modifier_problem` (every part of a modifier must be the `key` of a modifier key, is_modifier = 1, of the same machine; must be empty). Scratch build: empty with all current data. Nothing to change; a new modifier needs its modifier key row first. Rebuild needed to have the view.

## Decisions to log

- 2026-12-27 | user | key_code.modifier stays as printed on the keys (CNTL, CTRL...) and is checked against the modifier keys of the machine (v_key_modifier_problem) | schema.sql

## Not verified

None.

## Contradictions

None.
