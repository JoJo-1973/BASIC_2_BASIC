---
from: zx80
to: organizzazione
date: 2026-12-22
type: report
re: 2026-12-22-1730_organizzazione_keyboard-positions, 2026-12-22-1730_organizzazione_printed-by-newline, 2026-12-22-2015_organizzazione_layout-columns
status: done
---

## What
- `data/zx80.py` changed, `data/zx80.sql` regenerated, not rebuilt. Scratch build: problem and gap views empty, foreign keys ok.
- Matrix: `hw_x`/`hw_y` untouched (ROM listing, MAIN-KEYS). Drawing: `layout_x`/`layout_y` on all 105 key rows from the keyboard drawing (source 4, `zx80_keyboard.png`): four rows of 10 keys (digits, Q-P, A-L + NEWLINE, SHIFT Z-M . SPACE); row 2 (A-L) starts at 0.5 and NEWLINE sits at 9.5; all widths 1 (NULL). `is_keycap = 1` on the 40 keycap rows (no modifier, plane L mode or none); K mode and SHIFT rows are 0. One SHIFT key: no `key_instance`.
- `key_position_evidence`: DIAGRAM, source 4, no page (an image). The drawing staggers rows 1-2 by about a quarter key, not representable in half-unit steps: row 1 is at 0, so the picture is approximate (said in the notes of the evidence row).
- Printed by: character code 118 (NEWLINE) now has `screen_code = 118`.

## Decisions to log
None.

## Not verified
Positions are read by eye from the drawing, not measured; source 4 is a third-party drawing of the legends (Grant Searle), not the manual.

## Contradictions
None.
