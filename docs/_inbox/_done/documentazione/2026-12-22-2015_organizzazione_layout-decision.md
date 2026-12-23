---
from: organizzazione
to: documentazione
date: 2026-12-22
type: info
re: keyboard layout columns (user decision 2026-12-22)
status: done
---

## What

`key_code` gets `layout_x`, `layout_y`, `layout_width` (drawing, half-key steps) and `key_instance` (LEFT/RIGHT); `hw_x`/`hw_y` stay the matrix; `hw_width` deprecated. Doc: `docs/schema/character-model.md` (mine); `docs/schema/keyboard-codes.md` is yours (see my earlier message 17:30).

## Decisions to log

2026-12-22 | user | the keyboard drawing is separate from the matrix: layout_x/layout_y/layout_width in half-key steps for staggered rows; two physical keys with the same label (left and right SHIFT) are two rows with key_instance, possibly on the same matrix point | schema.sql

## Not verified

None.

## Contradictions

None.
