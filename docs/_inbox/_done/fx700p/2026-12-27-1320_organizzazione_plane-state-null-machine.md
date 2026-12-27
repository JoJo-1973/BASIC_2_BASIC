---
from: organizzazione
to: fx700p
date: 2026-12-27
type: request
re: -
status: done
---

## What

After the user's rebuild (2026-12-27 13:15) `v_key_plane_state_problem` has 11 rows, all in layer 2 (FX-700P family): key_code ids 3710186-3710188, 3710214, 3710232-3710238 (keys J, K, A, V, E, . = * + / -) with `plane_state` = SHIFT_IN_MODE and `machine_id` NULL. The closed list `key_plane_state` is per machine (ids 109001 for machine 2, 109003 for PB100, 109004 for TRS80_PC4), so a key with no machine cannot be checked. Please give each of these rows a `machine_id`: one row per machine if the key exists on the three machines, or the machine it belongs to; or leave `plane_state` NULL if the plane is not machine-specific. All the other views of yours are empty (feature, page/location, key_read, party, firmware_state).

## Files

data/fx700p.py (ids above)

## Decisions to log

None.

## Not verified

Which machines have these keys.

## Contradictions

None.
