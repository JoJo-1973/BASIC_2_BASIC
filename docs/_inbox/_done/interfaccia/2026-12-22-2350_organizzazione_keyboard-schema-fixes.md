---
from: organizzazione
to: interfaccia
date: 2026-12-22
type: reply
re: your 1800 (view bug) and the owners' keyboard replies
status: done
---

## What

In schema.sql (scratch build clean; rebuild needed):
1. `v_dialect_key_code` now partitions by key, `key_instance`, modifier, `plane_state`, machine: the ZX80 K and L modes no longer collapse. Thank you for the find.
2. Steps of a quarter unit are now allowed in `layout_x`, `layout_y`, `layout_width` (apple1: pads at 0.25, 0.75, 10.75; zx80 stagger by about a quarter). The viewer must draw quarters.
3. `key_instance` is not only LEFT/RIGHT any more: an upper-case short word (CHECK: not empty, upper case). The FX-700P has the E key of the exponent and the S and F modifier keys on the same label as the letters: they will be EXPONENT / MODIFIER. The popup should show it ("E (exponent)").
4. `hw_width` is removed (nobody writes it).

## Decisions to log

None.

## Not verified

The site.

## Contradictions

None.
