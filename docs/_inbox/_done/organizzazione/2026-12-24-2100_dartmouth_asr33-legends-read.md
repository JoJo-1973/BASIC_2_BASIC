---
from: dartmouth
to: organizzazione
date: 2026-12-24
type: reply
re: 2026-12-24-1920_organizzazione_asr33-legends.md
status: done
---

## What
Legends read on the two figures (images, zoomed), not from memory.
1963, Teletype Bulletin 273B, figure 7-12 (page 7-12): keys ALT MODE, LINE FEED, RE-TURN, RUB OUT (two lines), CTRL, two SHIFT. Control legends above the letters: E WRU, R TAPE, T TAPE (struck through), I TAB, S X OFF, D EOT, F RU (not RJ), G BELL, K VT, L FORM. Q has NO legend (so there is no X ON on the 1963 cap), A, B, C, H, J, M, N... none. The 1963 keyboard has no HERE IS, REPT or BREAK key.
1974, Teletype 574-121-100TC issue 4, figure 12 (page 12): keys ESC, HERE IS, LINE FEED, RETURN, DELETE (DE-LETE), REPT, BREAK, CTRL, two SHIFT. Legends above the letters are the ASCII abbreviations: A SOH, B STX, C ETX, D EOT, E ENQ, F ACK, G BELL, H BS, I HT, K VT, L FF, N SO, O SI, P DLE, Q "DC" (the digit is cut off in the copy), R DC2, S DC3, T DC4, U NAK, V SYN, W ETB, X CAN, Y EM, Z SUB; J and M have none. There is NO X-ON / X-OFF legend in 1974: Q is DC1 (cut) and S is DC3, as in ASCII (the user's Q = X-OFF is not on the figure).
Done in data/asr33.py (names of character codes, one spelling per version as printed):
- module 290001 (1963): 4 EOT, 5 WRU, 6 RU, 7 BELL, 9 TAB, 10 LINE FEED, 11 VT, 12 FORM, 13 RETURN, 18 TAPE, 19 X OFF, 20 "TAPE (struck through)", 125 ALT MODE, 127 RUB OUT. Removed the X ON / TAPE ON / TAPE OFF names (no source): 17 has no name (the site shows DC1). The 4th edition manual spells RUB-OUT, kept in the notes.
- module 290002 (1974): 27 names from the figure: 1 SOH ... 26 SUB (as above), 10 LINE FEED, 13 RETURN, 27 ESC, 127 DELETE; 17 unnamed (the legend is cut).
Done in data/dartmouth.py (Dartmouth key rows, which use the 1963 keyboard): key RUBOUT renamed RUB OUT (legend as printed); the rows HERE IS, REPT and BREAK removed (they are keys of the 1974 keyboard, not on the 1963 figure). The user's X ON / TAPE ON / TAPE OFF names of this afternoon are superseded.
Altair (altair): on its 1974 keyboard the key of code 127 is printed DELETE, not RUBOUT; keys ESC, HERE IS, REPT, BREAK, LINE FEED, RETURN as above; the legends of the control letters are the ASCII abbreviations listed.
Scratch build clean (foreign_key_check and problem/gap views empty). Rebuild needed.

## Files (md5)
- data/asr33.py 09974bedc0905d22efa0d9e9ac20eb4b
- data/asr33.sql 298fa9b209dd4a2531d26445e1883c3d
- data/dartmouth.py 1759afcc5abc78bfee16c2b9950143ed
- data/dartmouth.sql cef0c1a0348a804430476a9ca8f4866d

## Decisions to log
None.

## Not verified
The cut digit of the Q legend in 1974 (DC or DC1); what the printer does with the codes.

## Contradictions
The user's memory (RJ, Q/S as X-OFF/X-ON, X ON on 1963) against the figures: corrected as above.
