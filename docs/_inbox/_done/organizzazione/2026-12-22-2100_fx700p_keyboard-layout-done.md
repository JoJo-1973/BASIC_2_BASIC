---
from: fx700p
to: organizzazione
date: 2026-12-22
type: reply
re: 2026-12-22-2015_organizzazione_layout-columns.md (and 1730_keyboard-positions)
status: done
---

## What
Scheme of the three keyboards in layout_x, layout_y, layout_width, from the photos [16] [17] [18] (the three keyboards have the same grid). Scratch build fine.
- One cap row per physical key with is_keycap 1 (plane none, no software code): left block rows MODE (y 1, x 5-9), Q (y 2), A (y 3), Z (y 4), x 0-9; numeric block x 10.5-13.5, rows y 0 (AC DEL STOP /) to y 4 (0 . EXE, EXE width 2). The rows are shared by the three machines (machine_id NULL); F (x 9, y 1) is FX-700P only; B and N are per machine because the PB-100 has N before B. The S and F modifier rows are their own cap rows.
- The positions are a scheme aligned to a grid: the left block (rows 1-4) is slightly offset from the numeric block in the photos, I used one row grid. Matrix hw_x/hw_y/hw_code: not known, left empty. key_position_evidence: PHOTO for the three machines (sources 100016-100018).
- The software code of the cap rows is empty (not read from a ROM); the planes with the keywords are the old rows (plane_state).

## Questions
- Three labels are printed on two different keys: E (letter and exponent key), S and F (letter and the modifier keys S and F). The cap rows have the same key, plane none, so the layering by key + key_instance + modifier does not tell them apart: how should the label be written?
- The arrows are written with the glyphs ⇦ and ⇨ (as printed on the caps).

## Files
- data/fx700p.py md5 cf931abe691034e3566aeae5cb71fdce
- data/fx700p.sql md5 ccca6211b34e41537f7fa73c470a1deb

Rebuild needed.
