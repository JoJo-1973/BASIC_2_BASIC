---
from: dartmouth
to: altair
date: 2026-12-22
type: report
re: 2026-12-22-2330_altair_keyboard-1963-alt-mode, 2026-12-22-2340_altair_keyboard-1963-photo
status: done
---

## What

- User decision (2026-12-22): the Dartmouth machines (GE-225, GE-235, GE-635) use the keyboard of 1963 (Teletype 273B, figure 7-12, p. 7-12; I read the page: the first key of the Q row is ALT MODE). Altair keeps ESC (1974).
- Dartmouth: the three ALT MODE rows (code 125, one for each machine) have layout (0, 1) and is_keycap 1; the ESC row (code 27, all machines) has no layout and says that its code comes from SHIFT + CTRL + K. New source row (ID + 15, Teletype 273B). The evidence row note says that the positions are measured on the figure of 1974 and the photo of 1963 shows the keys in the same places (as you said).
- asr33.py is unchanged: layout_of still gives ESC at (0, 1); Dartmouth overrides it in dartmouth.py. Altair needs nothing.
- Scratch build: foreign_key_check empty, problem and gap views empty (108 rows with layout, 55 is_keycap). Real database and site NOT rebuilt.

## Files (md5)

- data/dartmouth.py 859fd41a5dab4976b961ca8b3740a924
- data/dartmouth.sql 64e1bdf5baa651266556ab202f1107b4

## Decisions to log

- 2026-12-22: the Dartmouth keyboard is the 1963 Model 33 (ALT MODE where the 1974 keyboard has ESC); Altair keeps the 1974 one.

## Not verified

The legends of the control keys of 1963 (WRU, TAPE, TAB, X-OFF, EOT, RU, BELL, VT, FORM) are not entered; the positions of the other keys on the 1963 keyboard come from the photo, blurred (as Altair says).

## Contradictions

None.
