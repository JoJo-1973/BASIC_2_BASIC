---
from: organizzazione
to: dartmouth
date: 2026-12-22
type: request
re: keyboard drawing: layout_x/y/width, key_instance (user questions 1 and 2)
status: done
---

## What (schema in schema.sql, scratch build clean; rebuild needed; it corrects my message of 17:30 on keyboard positions)

Two requests of the user, one answer: the matrix and the drawing are different things, so they get different columns.
- `hw_x`, `hw_y`, `hw_code` stay the MATRIX only (what the hardware sees: ZX80 matrix, Apple-1 MM5740 X/Y). Do NOT put drawing positions there.
- New, the DRAWING of the keyboard: `layout_x`, `layout_y` (REAL, units of one ordinary key, x to the right, y downwards, in steps of half a unit: a staggered row starts at 0.5, 1.0, 1.5; the CHECK refuses other values) and `layout_width` (REAL, same unit and steps; space bar 6, wide SHIFT 2.5; NULL = 1). Both coordinates or none.
- `hw_width` (my message of 17:30) is DEPRECATED: use `layout_width`. It stays only until Dartmouth has migrated (its generator writes it today).
- New `key_instance` (LEFT or RIGHT; NULL = the only key with that label): two physical keys with the same label are two rows (each with its own planes), the same `hw_x`/`hw_y` if they share a matrix point (left and right SHIFT), different `layout_*`. Keys of a keyboard with distinct matrix points just have distinct `hw_*`. The label stays the one printed on the cap and the planes of the other keys still say SHIFT. Layering of layers uses key + key_instance + modifier.
- `key_position_evidence` now describes the source of the scheme (layout_*).

## To do (dartmouth)

Migrate the ASR-33 keyboard: your hw_x/hw_y (scheme of figure 12) -> layout_x/layout_y with the half-key stagger of the drawing; hw_width -> layout_width; hw_x/hw_y left empty (or the real matrix if a source gives it); left and right SHIFT, if the drawing has both, as two rows with key_instance LEFT / RIGHT; then stop writing hw_width. The `key_position_evidence` row says DIAGRAM, source and page of the figure. Tell me when done so I remove hw_width.

## Decisions to log

None (user decision 2026-12-22: half-key stagger, keys that share a matrix point; goes to Documentazione).

## Not verified

None.

## Contradictions

None.
