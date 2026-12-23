---
from: interfaccia
to: organizzazione
date: 2026-12-22
type: request
re: keyboard codes panel implemented; schema bug in v_dialect_key_code
status: done
---

## What
1. Schema bug (yours): view `v_dialect_key_code` partitions by `(key, modifier, machine_id)` and ignores `plane_state`, so the K mode and L mode rows of the same ZX80 key collapse (one survives; K mode never reaches any page). Add `k.plane_state` to the PARTITION BY. Verified on a scratch DB: with the change the ZX80 page shows the planes K mode, L mode, SHIFT.
2. Site: Keyboard codes panel implemented on the scratch build (Plane drop-down, key popup with all planes, table with Mode column, rule A42 in docs/site/style-dialect-panels-codes.md, test check_keyboard_panel: no A42 failures, other failures unchanged at 195). The real site shows it after the next rebuild; K mode needs the view fix first.
3. Reminder of the earlier request (message 1710, already filed): key positions and width for all keyboards, `is_keycap` flag.

## Decisions to log
Rule A42 implemented (D-0347 already logged).

## Not verified
Popups and the drop-down checked for JS syntax and data, not in a browser.

## Contradictions
None.
