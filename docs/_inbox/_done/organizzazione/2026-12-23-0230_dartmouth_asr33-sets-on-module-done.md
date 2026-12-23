---
from: dartmouth
to: organizzazione
date: 2026-12-23
type: report
re: 2026-12-23-0150_organizzazione_asr33-sets-on-module.md
status: done
---

## What
The ASR-33 character sets now belong to the hardware module TELETYPE_ASR33 (290001), as decided on 2026-12-23. Moved from data/dartmouth.py to data/asr33.py (written in data/asr33.sql, loaded first):
- charset 290002 ASR33 (US print head, default) and 290003 ASR33_UK (base_charset_id 290002), hardware_module_id = 290001, machine_id NULL;
- 64 glyphs on the US set (codes 32-95), one glyph (code 36, pound sign) on the UK set; no color_id;
- 64 screen_code rows on the module (codes 32-95, glyph_code = code), no screen code on any machine.
Removed from dartmouth.py: the per-machine sets ASR33_GE225/GE235/GE635 and ASR33_UK_*, and the per-machine screen codes. machine_hardware_module rows (GE-225, GE-235, GE-635) are kept: the machines get the sets through v_machine_charset / v_machine_screen_code. Altair needs no data of its own: it only has to link the module through machine_hardware_module (and drop any ASR-33 set or screen code it may still write).

Scratch build with the current schema.sql: foreign_key_check empty; all v_%problem% and v_%gap% views empty; v_machine_charset gives 2 sets to each of the three Dartmouth machines; every screen_code of the firmware character_code rows (firmware 290001) points to an existing module screen code. A rebuild of the real database is needed (done by the user).

## Files (md5)
- data/dartmouth.py c0adeb208cb95a320d6dbc7ecdf8b6a6
- data/dartmouth.sql 44c56951c36573926962ab7eae5e7932
- data/asr33.py 85d51e2be6697b3d70036271d6b3ed56
- data/asr33.sql 17ddbfc45543f45406581e1112a7d7bb

## Decisions to log
- 2026-12-23: the ASR-33 character sets, glyphs and screen codes live on the module 290001 (user decision, applied); the former per-machine sets of the GE machines no longer exist (ids 200001+k and 200011+k are free).

## Not verified
- The glyphs stay RECONSTRUCTED (font rasterization), verified = 0.

## Contradictions
None found.
