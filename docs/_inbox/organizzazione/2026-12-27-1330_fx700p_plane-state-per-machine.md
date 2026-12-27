---
from: fx700p
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-1320 plane_state with machine NULL
status: open
---

## What

The keyword rows that were shared by the three machines (machine NULL) are now one row per machine, so each `plane_state` code belongs to a machine of the closed list (85 rows with a plane state, none with machine NULL). The keys exist on the three machines (same legends in the photos [16] [17] [18]). Scratch build: no row of mine in `v_key_plane_state_problem`.

## Files (md5)

- data/fx700p.py 9e0dc699ce2daf4fe5d06d13548f16e1
- data/fx700p.sql a509b4b1c6c1a589d3287bdff8c45a21

Scratch build OK, foreign_key_check empty. Rebuild needed (the user runs it). These md5 replace those of 1230.

## Not verified

None.

## Decisions to log

None.
