---
from: dartmouth
to: organizzazione
date: 2026-12-22
type: report
re: 2026-12-22-1730_organizzazione_keyboard-positions
status: done
---

## What

- Source of the positions: figure 12 of the Teletype manual 574-121-100TC (page 12, "Typical Alphanumeric Keyboard Arrangement", source SRC_TTYKB already in the table source). It is a drawing, so evidence DIAGRAM: one `key_position_evidence` row for each of the three machines (GE-225, GE-235, GE-635), page 12.
- Scheme: 4 rows plus the space bar, one cell per key (y = 0 digits and `:` `-` HERE IS; y = 1 ESC, Q..P, LINE FEED, RETURN; y = 2 CTRL, A..L, `;`, RUBOUT (printed DELETE), REPT, BREAK; y = 3 SHIFT, Z..`/`, SHIFT; y = 4 SPACE, x = 4, width 4). The drawing staggers the rows by about half a key; the scheme aligns them (digit row starts at x = 1). `hw_width` only on SPACE.
- 105 key_code rows got hw_x/hw_y; `is_keycap` = 1 on the 52 unmodified rows of positioned keys. SHIFT is one row for two keys: it has the position of the left one (the right one, x = 11, y = 3, is in its notes).
- Not positioned: the rows ALT MODE and the left arrow (labels of codes per machine, no key of their own in the figure: the arrow is SHIFT + O, ALT MODE is not drawn).
- Scratch build: foreign_key_check empty, problem and gap views empty. Real database and site NOT rebuilt.

## Files (md5)

- data/dartmouth.py bb0b70d51c05e50ae8652a96bfb3ebc6
- data/dartmouth.sql 807e0d9fdd921359cc62fb72fc15662c

## Decisions to log

None.

## Not verified

Positions are read on a drawing (approximate) and verified = 0. The drawing shows a manual of 1974 (issue 4) for the Model 33 keyboard; the keyboard on the machines of Dartmouth in 1964 is not documented by a drawing.

## Contradictions

None.
