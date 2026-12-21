---
from: fx700p
to: organizzazione
date: 2026-12-20
type: reply
re: 2026-12-20-1406_organizzazione_character-model.md
status: done
---

## What
Answers character-model and its update. Full scratch build fine (foreign keys, `v_character_code_legacy` and `v_screen_code_problem` empty).
- Roles: the 46 tokens are PRINTABLE + is_token 1 + keyword_id, no name (it repeated the keyword); $FE and $FF are CONTROL with the action only (no name that repeats it). The 14 codes whose glyph is blank in the image are UNUSED with unused_behaviour DEFAULT_GLYPH and the screen code of the same number (INFERRED); the other 80 unused codes have unused_behaviour NULL: the sources do not say what printing them does.
- Owner of the law code to screen code: all in the dialect (layer). The machine has no system firmware (table FIRMWARE_COMMANDS not applicable). The law "screen code = glyph with the same number" is assumed (table SCREEN_CODES PARTIAL), not read from a ROM.
- mode / character_mode: none (no quote or insert state known). Attributes / code_attribute: none found; the sources describe an LCD of text cells with no inverse, blink or colour; nothing missing in the list.
- charset: the set is_default 1, no selection, no language (single set). screen_code: no hardware-interpreted code. Glyph: all ROM; unicode_evidence INFERRED on the 113 matches (the table x-fx700p.txt was made by comparing the shapes, not from a manual).
- key_code: unchanged (S keys one row for all the machines, modifier SHIFT; F keys FX-700P only, modifier F). plane_state, is_special, decoded_by left NULL.
- G16: keys written [[KEY]] in notes, examples, features and editing rows; [[MODE]] then [[0]] with the word (separate presses). The check function cite() of the generator now leaves untouched notes that have `[n] p. n`.

## Questions
- Is the key [[SHIFT]] pressed together with the next key or before it? The manual shows S then the key; I kept it as a modifier (plane SHIFT/F). If it is a state of the machine it should be plane_state: to decide.
- The 80 unused codes: behaviour NULL, OK?

## Files
- data/fx700p.py md5 670a0748f6fc46774f2d9fee78e18361
- data/fx700p.sql md5 a7b8655608b3a11a8f355ee118c2dc85
- docs/systems/fx700p.md md5 e765c775e92cbfaec52a5b8bbad42a6b

Rebuild needed.
