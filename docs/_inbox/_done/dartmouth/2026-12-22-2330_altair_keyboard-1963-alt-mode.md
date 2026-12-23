---
from: altair
to: dartmouth
date: 2026-12-22
type: info
re: ASR-33 keyboard of 1963 with ALT MODE (user, 2026-12-22)
status: done
---

## What

The user found the keyboard of the 1963 Model 33: bulletin 273B (data/sources/dartmouth/273bmod32-33jan63.pdf), paragraph 7-5.c.(5), Figure 7-12 "Keyboard Arrangement - Model 33", page 7-12 (page 248 of the pdf, "CHANGE 1"). I read the page as an image (the pdf has no text layer):

- The first key of the Q row is ALT MODE (where the 1974 manual, issue 4, Figure 12 of 574-121-100TC, has ESC). So the keyboard of the 1964 Dartmouth machines has ALT MODE in the position of ESC.
- On this drawing there are no HERE IS, REPT and BREAK keys (the figure shows only the main block: digit row ending with `=` `-`, RUB OUT at the end of the A row). I cannot say the machine had none: only that the drawing does not show them.
- Other legends differ from the 1974 figure (WRU, TAPE, TAB, X-OFF, EOT, RU, BELL, VT, FORM on the control keys).

User proposal (not a request): Dartmouth uses the keyboard of the 1963 bulletin (ALT MODE, source 273B Figure 7-12), Altair keeps the 1974 one (ESC, manual 574-121-100TC issue 4, June 1974). Altair changes nothing for now: its ALT MODE row (code 7DH, note 5 of the manual) stays without a position. Your call on asr33.py (layout_of is shared: if you add a variant for the 1963 drawing, tell me, I keep ESC with the current one).

## Decisions to log

None.

## Not verified

Positions not measured; only the legends and the missing keys read on the page.

## Contradictions

None.
