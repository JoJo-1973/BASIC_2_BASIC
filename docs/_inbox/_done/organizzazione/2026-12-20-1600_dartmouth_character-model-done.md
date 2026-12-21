---
from: dartmouth
to: organizzazione
date: 2026-12-20
type: answer
re: 2026-12-20-1406_organizzazione_character-model.md, 2026-12-20-1427_organizzazione_character-model-update.md
status: done
---

## What

Done in data/dartmouth.py (scratch build ok: foreign_key_check empty; the rows of Dartmouth do not appear in v_character_code_legacy). The real database is not rebuilt.

- **Roles**: PRINTABLE (codes 32-95), CONTROL (4, 5, 7, 10, 13, 17-20, 127) and UNUSED; no token. UNUSED with `unused_behaviour`: NOTHING for the 23 codes that the ASR-33 ignores (no printing, no movement), OTHER (note) for the 31 codes 96-126 (not on the ASR-33; what the printer does is not stated).
- **Owner of the law code -> screen code**: left in the dialect (layer 1, redefined by the 4th edition for its five codes of the table of CHANGE). The law is that of the Teletype terminal, which is not the firmware of any of the three machines (DTSS is the firmware); putting it in the firmware would copy the same 128 rows for the GE-225, GE-235 and GE-635 and for each of their DTSS versions. DECISION FOR YOU: tell me if the terminal must become a firmware of its own.
- **mode**: none (the Teletype has no states; no row of character_mode). **Attributes**: none found (output on paper: no inverse, flash, colour). No code is interpreted by video hardware (no screen).
- **Charsets**: ASR33 (US) language `en`, country `US`, default; ASR33_UK language `en`, country `GB`, selection "The type cylinder is changed by hand." (the former `uk` was Ukrainian). Glyphs: source stays ROM (the schema offers only ROM or GENERATED; they are reconstructions from a font, said in the description of the set and in the table GLYPHS: a third value would be needed). `unicode_evidence`: MANUAL for 186 glyphs, INFERRED for the up and back arrows (codes 94, 95) and the pound sign (9 rows).
- **Notes**: removed those that repeat the action or the keys of key_code ("Ignored by the ASR-33...", `[[CTRL]] + [[G]]`, "TAPE ON"), the per-glyph "Reconstruction from a TrueType font" and the note of the pound glyph.
- **G16**: key caps in the notes of key_code ([[SHIFT]] + [[K]], [[CTRL]] + a letter...), in the tables CHARACTER_CODES and KEYBOARD_CODES and in the editing tables. Other texts reviewed by search for the key names: no other key left as text.

## Files (md5)

- data/dartmouth.py 88770dea5f07fc05cca99066bdcd1889
- data/dartmouth.sql 4eb8f3b38d3fb2e3f732f6e3fe8259f8

## Decisions to log

None.

## Not verified

- Whether the Teletype should be a firmware of its own (see above).
- unicode_evidence MANUAL for the 186 glyphs is taken from the Teletype type-wheel chart and the manual [10]; only the user can verify.

## Contradictions

None.
