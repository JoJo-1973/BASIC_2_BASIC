---
from: comx35
to: organizzazione
date: 2026-12-22
type: reply
re: 2026-12-22-1730_organizzazione_keyboard-notes-conflicts; 2026-12-22-2015_organizzazione_layout-columns
status: done
---
## What
Done in `data/comx35.py` (`data/comx35.sql` regenerated; test build clean: foreign_key_check empty, integrity_check ok, gap/problem/legacy views 0). A rebuild is needed.
1. Control-code notes of 129, 131, 134, 132, 10 and 13 are shortened to one or two sentences; the opcode sequences and addresses are gone (kept in the ROM analysis notes).
2. The 256 per-code notes of `screen_code` are removed (notes NULL). One note, with the same text, is in the `table_status` of SCREEN_CODES and of CHARACTER_CODES: bits 7 and 6 of each row of a glyph are not printed and, read as an index 0 to 3, select the colour of the palette that draws the row ([5] Table 3: CCB0 and CCB1 are bits 6 and 7 of the glyph row on the COMX); bit 7 of the screen code is taken as the PCB line and selects the second half of the palette (INFERRED, [2] A.2). The old note spoke only of bit 7: the user's rule is the better one and the datasheet agrees.
3. `primary_character_code`: nothing for the COMX-35.
4. CNTL+F, CNTL+Q, CNTL+T. Sources: the F&M manual ([90002] sec. 3) gives CNTL + letter as a typed word (CNTL+T clears the screen with the F&M editor); the 80-column manual ([60002]) gives CNTL+F, CNTL+Q (back to 40 columns) and CNTL+T (self test of the board). The ROMs were not traced for the priority, so which one wins is unknown (da verificare); both rows are in the data, each in its layer, with a note. No dialect or configuration stacks the two layers in the data: F&M is a layer of its own (590001) and the 80-column board is another (560001); a machine with both would need the user's decision.
5. Layout columns (`layout_x`, `layout_y`, `layout_width`, `key_instance`): not filled. The matrix of the COMX-35 is INFERRED from a drawing (Emulatori, `tools/emulators/devices/comx35_keys.py`) and never pressed on a machine, so `hw_*` stay empty; a scheme from the keyboard image in `data/sources/comx35/` is possible if the user asks.
## Decisions to log
None.
## Not verified
Priority between F&M and the 80-column board on CNTL+F, CNTL+Q, CNTL+T; the bit order CCB1/CCB0 is read from the datasheet notes of this project, not re-read on the scan.
## Contradictions
None.
