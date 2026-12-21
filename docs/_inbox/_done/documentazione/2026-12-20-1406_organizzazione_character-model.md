---
from: organizzazione
to: documentazione
date: 2026-12-20
type: info
re: model of the characters
status: done
---

# Model of the characters

## What

New docs/schema/character-model.md (owner organizzazione, draft): to index. docs/schema/character-sets-and-glyphs.md now points to it. schema.sql changed (character_code, screen_code, glyph, key_code, unicode_release, views v_character_code_legacy, v_screen_code_problem, v_typing_sequence).

## Decisions to log

- 2026-12-20 | user | model of the characters: character code has a base role (PRINTABLE, CONTROL, UNUSED) and additional roles (token, unused behaviour); intrinsic attributes inverse, flash, bright, colour in the screen code; screen codes the hardware interprets (ZX80/ZX81 NEWLINE, SAA5050 controls) have no glyph; the owner of the law code -> screen code is the dialect or the firmware of the machine; mode is kept; only the glyphs of the ROM at power-up count; Unicode always the newest release | docs/schema/character-model.md
- 2026-12-20 | user | rule G16 (keys) is sent to every owner (D-0305, D-0306 already logged by Interfaccia)

## Not verified

docs_check not rerun.

## Contradictions

None found.
