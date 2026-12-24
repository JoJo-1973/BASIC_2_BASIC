---
from: dartmouth
to: organizzazione
date: 2026-12-24
type: reply
re: 2026-12-24-1750_organizzazione_names-of-codes.md
status: done
---

## What
Names of the ASR-33 codes (module TELETYPE_ASR33, data/asr33.py, shared by the Dartmouth machines and the Altair), filled with the user's answers of 2026-12-24:
- character_code.name: 4 EOT, 5 WRU, 7 BELL (manual), 9 TAB, 10 LINE FEED, 11 VT, 12 FORM, 13 RETURN, 17 X ON, 18 TAPE ON, 19 X OFF, 20 TAPE OFF, 127 RUB-OUT (manual). The other control codes (0-3, 6, 8, 14-16, 21-31, 96-126) have no name: the site shows the ASCII abbreviation it derives.
- screen_code.name: only code 32, SPACE (a screen code with no glyph of its own); the other 63 are the printed character (NULL).
- key_code.key: already the cap legends (ALT MODE, BREAK, CTRL, ESC, HERE IS, LINE FEED, REPT, RETURN, RUBOUT, SHIFT, SPACE and the characters).
Asked the user: DC1-DC4 (X ON / TAPE ON / X OFF / TAPE OFF; the X ON and the two TAPE ON/OFF are his completion of the legends X OFF and TAPE) and whether to name the codes with a 1963 keycap legend (yes). Names from the 1963 keyboard are still "to verify" (legends read on figure 7-12 of Bulletin 273B). Note: the names differ from the abbreviations in the notes (BEL, ENQ (WRU), DC1...), which stay as text. Scratch build clean (foreign_key_check empty). Rebuild needed.
Altair: nothing to do (shared module); if altair.py names the same codes itself, remove them.

## Files (md5)
- data/asr33.py 20a9a8c6dcf84cfe6211a3a804018559
- data/asr33.sql e0b3258e799d492b896a554c88398227

## Decisions to log
None.

## Not verified
The legends of the 1963 keycaps; X ON and TAPE ON/OFF are not read on a cap.

## Contradictions
None.
