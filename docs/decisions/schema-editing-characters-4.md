---
owner: chat "Documentazione"
scope: Schema, characters, names of codes and the ASR-33, newer decisions from D-0398 moved from docs/DECISIONS.md; older ones are in docs/decisions/schema-editing-characters-3.md
status: stable
last_review: 2026-12-27
cap: 15 KB
---

D-0398 | 2026-12-24 | user | every character code, screen code and key code has a name decided by the machine owner: printable = the printed character; not printable = the keycap; control code = the name usual for that machine; in doubt ask, do not invent (A44) | docs/site/style-dialect-panels-codes.md
D-0400 | 2026-12-24 | user | codes have names: screen_code.name (nullable, new); FX-700P $FE COLON, $FF EOL; ZX80 code 1 Quote, screen 118 NEWLINE; Apple-1 $80-$9F named after the key (CTRL + key), $DF BACKSPACE, 0-31 and $7F unnamed; Altair 03H/0FH CTRL + C/O; COMX UNUSED unnamed, 80-column controls 2,6,8,12,17,20 descriptive; keys pressed together joined by " + "; rebuild needed | docs/schema/character-model.md
D-0401 | 2026-12-24 | user | two versions of the Teletype ASR-33: TELETYPE_ASR33 (290001, 1963, ALT MODE, GE machines) and TELETYPE_ASR33_ESC (290002, 1974, ESC, Altair); sources Bulletin 273B fig. 7-12 and 574-121-100TC fig. 12; years of use and Altair BASIC pairing not known; note 5 (ALT MODE) to verify | data/asr33.py
D-0402 | 2026-12-24 | Organizzazione | a printable code may have an effect: character_code.action is allowed on PRINTABLE (Altair @ cancels the line, _ deletes the last character) | schema.sql
D-0404 | 2026-12-24 | user | where a photograph and a diagram differ, the photograph wins (applied to the legends of the ASR-33 module 290002, ESC keyboard: X-ON on Q, X OFF on S, BELL on G, RUB OUT) | data/asr33.py
D-0405 | 2026-12-24 | user | the photo of the ALT MODE keyboard (data/sources/dartmouth/ASR-33_ALT_MODE.jpg, undated, provenance not recorded) shows HERE IS, REPT and BREAK: the names of the 1963 module follow the legends visible on it | data/asr33.py
D-0407 | 2026-12-24 | Dartmouth | names of the ASR-33 character codes are the legends printed on the caps, one spelling per version: 290001 (1963; Bulletin 273B fig. 7-12, photo ASR-33_ALT_MODE.jpg) and 290002 (photo teletype-model-33-top.jpg, undated); other codes show the ASCII abbreviation derived by the site; the ALT MODE keyboard has HERE IS, REPT, BREAK rows (no code), source id 200016; Q of the 1963 figure has no legend (code 17 unnamed) | data/asr33.py
D-0408 | 2026-12-24 | user | the legends printed above the letters of the ASR-33 keyboard (X-ON, X OFF, BELL) are names of the codes in the module, not key rows of their own: the keys stay CTRL + Q, CTRL + S, CTRL + G (Altair rows follow the photograph) | data/altair.py, data/asr33.py
D-0409 | 2026-12-25 | user | COMX-35 40-column character sets in two variants, PAL (9 rows) and NTSC (first 8 rows, database charset_display, TESTED), each with its own fonts and sheets (charsets/comx35-40col-<version>-pal and -ntsc); mappings equal in the two standards, NTSC glyphs keep the PAL code points (0x08 blank on NTSC) | docs/schema/unicode-charsets-sets.md
D-0410 | 2026-12-25 | user | character codes whose symbol is typed as a token (ZX80 16-26: SHIFT + I gives $DA) show a T mark in the grid and "Typed as ... gives token $XX" in the popup (approved on mockup B) | docs/site/style-dialect-panels-codes-2.md
