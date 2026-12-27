---
from: organizzazione
to: comx35
date: 2026-12-27
type: request
re: closed list of key plane states (key_plane_state)
status: done
---

## What

User decision 2026-12-27 (case 2 of the free-text columns): the states that change the plane of the keys become a closed list per machine. schema.sql (scratch build clean; rebuild needed): new table `key_plane_state(machine_id, code, text, notes)`, `key_code.plane_state` now holds the CODE (upper case, digits, underscore), view `v_key_plane_state_problem` (key rows whose plane_state is not a code of their machine; must be empty). Today it lists all 7 spellings below until the owners migrate: write the rows of `key_plane_state` in your generator (explicit ids in your block) and change `plane_state` of your key rows to the code.
Machine COMX35: 'KEYWORD_MODE' (already a code). Add the row KEYWORD_MODE = 'Keyword mode' (or the text you prefer, English, short).

## Decisions to log

None (logged by documentazione).

## Not verified

None.

## Contradictions

None.
