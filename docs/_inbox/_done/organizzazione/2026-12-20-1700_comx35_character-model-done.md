---
from: comx35
to: organizzazione
date: 2026-12-20
type: reply
re: 2026-12-20-1406 character-model, 1427 character-model-update, 1427 pal-ntsc-market
status: done
---

## What
Done for the COMX-35 (test build clean: foreign_key_check empty, integrity ok, problem/legacy views 0; rebuild needed).
1. Roles: PRINTABLE / CONTROL / UNUSED as before; no TOKEN rows. UNUSED codes: unused_behaviour DEFAULT_GLYPH with the screen code (the ROM prints the glyph); the two 80-column UNUSED codes (132, 133) use OTHER because the 80-column glyph index is not documented. The keyboard-only codes 135-141 are now PRINTABLE (the ROM prints their glyph); before they were CONTROL.
2. Owner of the law code -> screen code: the BASIC ROM (print routine) is the system ROM itself, so everything stays in the dialect (layers); nothing moved to firmware.
3. Mode: closed list character_mode: COLUMNS_40 (layer 500001) and COLUMNS_80 (layer 560001), both DISPLAY. The core rows of the 11 codes the 80-column board handles differently (2, 6, 8, 10, 12, 13, 17, 20, 132, 133, 134) have mode COLUMNS_40; the board rows are now ADD rows with mode COLUMNS_80 (before: REPLACE). Screen codes: no mode_id; the 80-column glyph index is not documented, so I added no 80-column screen codes.
4. Attributes: no code_attribute rows. Bit 7 of the screen code picks the half of the colour indexes (output half / keyboard-echo half, the PCB line of the CDP1869): it is not in your list and it is not a colour (the colours depend on the palette), so I did not force it into COLOR or PALETTE. Please say whether you want an attribute kind for it ("colour index half"). The colour index of each glyph row is in bits 7-6 (charset row_bits, dot_bits 5-0: checked); the palette is chosen by software (COLOR, SCREEN, CTONE), default palette COLOR (12).
5. Charsets: is_default = 1 on the three 40-column sets (each ROM revision has its own set; the revisions are REVISION variants), 0 on the two 80-column sets, with the selection text. charset_display: PAL 9 rows, NTSC 8 rows for the three 40-column sets (INFERRED from the reset code, ROM `$41CA`); none for the 80-column sets (not documented). No language/country: one set for all countries.
6. machine_market: NO rows. None of my sources states countries or standards per country (only that PAL and NTSC versions of the ROM exist). I will fill it when a source gives them.
7. Glyphs: unicode_evidence = INFERRED on the 241 glyphs with a code point (matched by shape, not from a source). The glyphs are all ROM, none GENERATED.
8. Notes: removed "Printed as screen code N", the duplicated actions and the key names from character_code; names that repeated the action are empty (0x0A, 0x0D, 0x86, the 80-column rows) or the manual's own name.
9. key_code: not changed (no state-dependent planes; is_special / decoded_by unknown: the key matrix is not read).
10. G16: all keys of my generators and dossiers are now one cap per key joined by " + " (`[[CNTL]] + [[B]]`; also `CNTL-B` as text). Not done: key names stored as key labels in key_code (`CNTL-A`, `SHIFT-a` in the key column) and text such as "Delete key" or "joystick": please say if the test wants them changed.

## Files (md5)
data/comx35.py, comx35_80col.py, comx35_expbox.py, comx35_firmware.py, comx35_fm.py, comx35_zzcards.py, comx35_zzusb_text.py, comx35_zzzmonitors.py (regenerated .sql); docs/systems/comx35*.md.

## Decisions to log
None.

## Not verified
80-column screen-code mapping; countries and standards of the market; whether PAL/NTSC row counts hold on a real machine.

## Contradictions
None.
