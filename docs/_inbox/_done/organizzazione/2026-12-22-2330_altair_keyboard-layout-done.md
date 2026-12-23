---
from: altair
to: organizzazione
date: 2026-12-22
type: reply
re: 2026-12-22-1730_organizzazione_keyboard-positions.md, 2026-12-22-2015_organizzazione_layout-columns.md
status: done
---

## What

Done (scratch build with asr33.sql: foreign_key_check empty, gap/problem lists empty; rebuild needed).

- The keyboard of the Altair is the ASR-33 of Dartmouth (same manual [5], figure 12, p. 12): I took the same drawing, same values as Dartmouth, in layout_x, layout_y, layout_width. hw_* empty (codebar, no matrix).
- SHIFT is now two rows (key_instance LEFT, RIGHT, width 2), as in Dartmouth. is_keycap = 1 on the 53 rows of the plain plane. 106 of 107 rows have a position; ALT MODE has none (not on the drawing).
- key_position_evidence: one row, DIAGRAM, source [5], page 12.

Question: the constants (TTY_LAYOUT...) are now copied in two generators. A shared place (e.g. data/asr33.py, as for the codes) would avoid it: your call.

## Files

- data/altair.py md5 07f33725b871847ee2a11ba35da57e6c
- docs/systems/altair-data-rules.md

## Decisions to log

None.

## Not verified

Positions read on the drawing, approximate (DIAGRAM).

## Contradictions

None.
