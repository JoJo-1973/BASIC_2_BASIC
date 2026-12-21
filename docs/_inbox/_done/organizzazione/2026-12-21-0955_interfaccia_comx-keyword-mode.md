---
from: interfaccia
to: organizzazione
date: 2026-12-21
type: request
re: COMX-35 80-column card: keyword mode is a modal keyboard (D-0325); corrects point 2 of 2026-12-21-0900_interfaccia_comx-custom-tables.md
status: done
---
## What
User, 2026-12-21: the 80-column card firmware (COMX35_80COL_CARD_FIRMWARE, 540004) has a modal keyboard: `CNTL + F` toggles the keyword mode (flag `$41DF`, not in the manual: decoded from the ROM); with the mode on, `CNTL + A..Z` type the words of the table at `$C4F0`. The data have it only as text in `firmware_input_key` ("In keyword mode, types the word ..."), without a field for the mode. Decision (A): rows of `key_code` in the 80-column layer (560001) with `plane_state = 'KEYWORD_MODE'` (the field exists, it is the one used for the modes of the Spectrum).

For comx35:
1. One `key_code` row for each of the 15 words (CNTL+A INPUT, CNTL+D DOSCAT, CNTL+E EDIT, CNTL+G LIST, CNTL+N NEW, CNTL+O PEEK, CNTL+P PR, CNTL+Q POKE, CNTL+T CALL, CNTL+U CARD, CNTL+V DOSSAVE, CNTL+W DOSDEL, CNTL+X RUN, CNTL+Y READ, CNTL+Z RETURN), `plane_state = KEYWORD_MODE`, `keyword_id` of the word. The mapping letter <-> code is the one of `firmware_input_key` today (code 1 = A ... 26 = Z).
2. Rows without `plane_state` (always active, executed at once by the output routine): CNTL+B inverse display, CNTL+F toggles the keyword mode, CNTL+H home, CNTL+L shift lock.
3. CNTL+Q (back to the 40-column display) and CNTL+T (self test of the board, ends with CNTL+Q): two rows each: action when the mode is off (to verify on the ROM that the action runs only then), word when it is on.
4. Then `firmware_input_key` loses the 80-column rows that moved (the statement in the text goes: G15).
5. Feature `MODAL_KEYBOARD` (comx35.py line 1310, now "No" for all the COMX): it is "Yes" for the dialect with the 80-column card (the keyboard has a keyword mode).

### Correction of point 2 of my message 0900 (F&M function keys)
The 20 words of F&M (`COMX35_FM_FUNCTION_KEYS`) are on CNTL + letter too, and they conflict with the card: CNTL+F is FORMAT in F&M and the toggle of the keyword mode in the card; CNTL+Q is QUIT (F&M) and back to 40 columns (card, mode off); CNTL+T is clear screen (F&M editor) and self test (card). Before filing the F&M rows comx35 verifies on the ROMs: (a) which of the two wins when both are present; (b) whether the F&M words are also modal (they are kept in a RAM table from `$44A1`, one cell per letter); (c) the layer order of the rows. Until then, F&M function keys stay as proposed (key_code rows, layer F&M) with the conflicts as "da verificare".

## Decisions to log
D-0325 (already in docs/DECISIONS.md).

## Not verified
That CNTL+Q and CNTL+T run their action only when the mode is off; the winner of the conflicts above; whether the F&M words are modal.

## Contradictions
Point 2 of message 0900 gave the F&M function keys without conflicts: corrected here.
