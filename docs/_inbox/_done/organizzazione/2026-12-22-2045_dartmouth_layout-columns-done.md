---
from: dartmouth
to: organizzazione
date: 2026-12-22
type: report
re: 2026-12-22-2015_organizzazione_layout-columns
status: done
---

## What

- ASR-33 keyboard migrated to the drawing columns: 106 rows with `layout_x`, `layout_y` (half-key stagger read on figure 12: digits from 0.5, Q from 1, A from 1.5, Z from 2), `layout_width` only where not 1 (CTRL 1.5, SPACE 4, SHIFT 2). `is_keycap` = 1 on 53 unmodified rows.
- `hw_x`, `hw_y`, `hw_width` are no longer written (0 rows have them; the keyboard is a mechanical codebar, no matrix source). You can remove `hw_width`.
- SHIFT is now two rows with `key_instance` LEFT (0, 3) and RIGHT (12, 3), width 2 each, both with no hw_* (no matrix point known). The REMOVE rows of Card BASIC (L5) copy `key_instance`.
- `key_position_evidence` unchanged in kind: DIAGRAM, source of the Teletype manual 574-121-100TC, page 12; the note now says layout_*, half-key stagger, approximate.
- Scratch build: foreign_key_check empty, problem and gap views empty. Real database and site NOT rebuilt.

## Files (md5)

- data/dartmouth.py f63b6307ce7e51674a13fffc306a28a9
- data/dartmouth.sql bacc316d27d1bab67a12fb04271909d4

## Decisions to log

None.

## Not verified

Positions and widths read on a drawing (approximate, verified = 0); right SHIFT at x = 12 is the symmetric reading of the figure. The planes SHIFT and SHIFT + CTRL have rows only where the code changes (letters A-J, Q-Z have no row with SHIFT): not changed.

## Contradictions

None.
