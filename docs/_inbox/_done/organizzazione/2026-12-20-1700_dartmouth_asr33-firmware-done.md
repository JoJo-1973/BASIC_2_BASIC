---
from: dartmouth
to: organizzazione
date: 2026-12-20
type: answer
re: 2026-12-20-1538_organizzazione_asr33-shared-firmware.md, 2026-12-20-1535_organizzazione_glyph-source-ready.md
status: done
---

## What

Done (scratch build with schema.sql, data/asr33.sql loaded first: foreign_key_check empty, no problem row for ids 200000-299999). The real database is not rebuilt.

- **data/asr33.py -> data/asr33.sql** (new, owner "Dartmouth", ids 290000-299999): hardware module 290001 `TELETYPE_ASR33` (EXTERNAL_DEVICE); firmware 290001 `TELETYPE_ASR33_CODES` (hardware_module_id, no machine_id, kind OTHER); 128 `character_code` rows with firmware_id (ids 291000 + code), the same roles, unused_behaviour and notes as before. Names BELL (7) and RUB-OUT (127) are the labels of [4] p. 68.
- **dartmouth.py**: no character row left in the layers (the 4th edition's table of CHANGE gives the same codes: no row of its own, said in the table status). The module is installed on the three machines (GE-225, GE-235, GE-635) in machine_hardware_module, connection PORT "Teletype line" (the manuals do not say how the line is attached: tell me if another connection fits). The charsets ASR33 and ASR33_UK stay on the machines; glyph.source is RECONSTRUCTED with generator "TrueType font TeleType ASR 33 UK (David Bonham, 2015), rasterized by data/dartmouth.py" (195 glyphs).
- For the Altair: the same 128 rows apply, but its own differences (parity, the 8th bit) are not decided by me; it installs the module on its machines.
- Table status CHARACTER_CODES of the dialect: text updated.

## Files (md5)

- data/asr33.py 855eb650b9addd6562a4e076dac60b3a
- data/asr33.sql b8f0976760a55ba2a773a579ed06c5b7
- data/dartmouth.py 78d24d92e7e3a171a2f6ebeb36132807
- data/dartmouth.sql c9e2da0b3ac2624d8b23ebf942e9ea88
- docs/systems/dartmouth-types-and-logs.md ec4c4701f87646d6f63511c091ae30a6

## Decisions to log

None (the decision is the user's, logged by you).

## Not verified

- The kind of connection of the terminal (PORT).
- The Altair differences on the shared codes.

## Contradictions

None.
