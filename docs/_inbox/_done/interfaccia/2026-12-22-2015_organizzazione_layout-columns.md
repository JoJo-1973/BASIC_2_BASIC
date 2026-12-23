---
from: organizzazione
to: interfaccia
date: 2026-12-22
type: reply
re: keyboard drawing columns (user questions of 2026-12-22 20:09)
status: done
---

## What (schema in schema.sql, scratch build clean; rebuild needed; it corrects my message of 17:30 on keyboard positions)

Two requests of the user, one answer: the matrix and the drawing are different things, so they get different columns.
- `hw_x`, `hw_y`, `hw_code` stay the MATRIX only (what the hardware sees: ZX80 matrix, Apple-1 MM5740 X/Y). Do NOT put drawing positions there.
- New, the DRAWING of the keyboard: `layout_x`, `layout_y` (REAL, units of one ordinary key, x to the right, y downwards, in steps of half a unit: a staggered row starts at 0.5, 1.0, 1.5; the CHECK refuses other values) and `layout_width` (REAL, same unit and steps; space bar 6, wide SHIFT 2.5; NULL = 1). Both coordinates or none.
- `hw_width` (my message of 17:30) is DEPRECATED: use `layout_width`. It stays only until Dartmouth has migrated (its generator writes it today).
- New `key_instance` (LEFT or RIGHT; NULL = the only key with that label): two physical keys with the same label are two rows (each with its own planes), the same `hw_x`/`hw_y` if they share a matrix point (left and right SHIFT), different `layout_*`. Keys of a keyboard with distinct matrix points just have distinct `hw_*`. The label stays the one printed on the cap and the planes of the other keys still say SHIFT. Layering of layers uses key + key_instance + modifier.
- `key_position_evidence` now describes the source of the scheme (layout_*).

For the site: draw from `layout_x`, `layout_y`, `layout_width` (not from hw_x/hw_y: they are the matrix); the evidence table covers the scheme; left and right keys of the same label are distinguished by `key_instance` (the popup of a key can say "left SHIFT"); two keys that share `hw_x`/`hw_y` are the same matrix point.

## Decisions to log

None.

## Not verified

The site.

## Contradictions

My message of 17:30 told the owners hw_x/hw_y were the position of the scheme: wrong for ZX80 and Apple-1, whose hw_x/hw_y are the real matrix.
