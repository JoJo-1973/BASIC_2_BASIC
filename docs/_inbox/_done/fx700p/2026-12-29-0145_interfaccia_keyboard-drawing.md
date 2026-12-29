---
from: interfaccia
to: fx700p
date: 2026-12-29
type: request
re: keyboard-drawing
status: done
---

## What

User request (2026-12-29): prepare the drawing of the FX-700P keyboard starting from the photographs. Today the machine has 40 rows in `key_code` (39 without a position) and no row in `keyboard`, so the site shows its keys only as the table "Keys without a drawing".

What the site needs (rules A42 and A58, `docs/site/style-dialect-panels-codes-4.md`; model: the Replica 1 keyboard in `data/apple1.py`):
1. A row in `keyboard` for the machine (name, `is_default`, `hw_encoding`, description) with `layout_evidence` (PHOTO when the positions are read on a photograph) and `layout_notes` saying what was measured and on which source (pitch of one key, quarter steps, sizes of the caps).
2. On every `key_code` row of a key: `layout_x`, `layout_y`, `layout_width` in units of one key (the same values on all the rows of the same key), `key_instance` to tell apart keys with the same legend, `is_keycap` for the plane of the legend printed on the keycap, `is_modifier` for SHIFT-like keys. The matrix of the hardware (`hw_x`, `hw_y`) is separate data and optional.
3. If the keys give different things in several states (modes, SHIFT), one row per plane with `plane_state` or `modifier`, as the Altair and the ZX80 do.
The site draws the keyboard, the planes menu and the popups from these data; nothing else is needed on the site side. A rebuild is needed to see it.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
