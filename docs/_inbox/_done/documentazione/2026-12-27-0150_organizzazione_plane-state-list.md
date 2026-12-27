---
from: organizzazione
to: documentazione
date: 2026-12-27
type: info
re: key_plane_state
status: done
---

## What

User decision 2026-12-27 (case 2 of the free-text columns): the states that change the plane of the keys become a closed list per machine. schema.sql (scratch build clean; rebuild needed): new table `key_plane_state(machine_id, code, text, notes)`, `key_code.plane_state` now holds the CODE (upper case, digits, underscore), view `v_key_plane_state_problem` (key rows whose plane_state is not a code of their machine; must be empty). Today it lists all 7 spellings below until the owners migrate: write the rows of `key_plane_state` in your generator (explicit ids in your block) and change `plane_state` of your key rows to the code.
Please add it to docs/schema/keyboard-codes.md.

## Decisions to log

- 2026-12-27 | user | the states that change the plane of the keys are a closed list per machine: table key_plane_state, key_code.plane_state holds the code | schema.sql

## Not verified

None.

## Contradictions

None.
