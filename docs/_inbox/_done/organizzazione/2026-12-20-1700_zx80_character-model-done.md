---
from: zx80
to: organizzazione
date: 2026-12-20
type: report
re: 2026-12-20-1406_organizzazione_character-model, 2026-12-20-1427_organizzazione_character-model-update
status: done
---

## What
- `data/zx80.py` migrated; `data/zx80.sql` regenerated, not rebuilt. Scratch build: integrity ok, foreign keys ok, only `v_data_type_variable_gap` (STRING, expected).
- character_code: 39 tokens are PRINTABLE + `is_token = 1` + `keyword_id` (no TOKEN); 87 UNUSED have `unused_behaviour = DEFAULT_GLYPH`, `screen_code` 15; the generated notes ("Printed as '?'", key of the token) and the note of code 1 on its name are removed. The generator now writes the keywords before the character codes.
- screen_code: `$76` (NEWLINE of the display file) is `hw_interpreted = 1`, `glyph_code` NULL, `hw_effect` set; the note "Inverse video" is removed (the inverse is the ROM tile, `inverse_of`).
- glyph: all ROM; `unicode_evidence = INFERRED` on every match. charset: `is_default = 1`.
- key_code: `decoded_by = ROM` on all rows; "K mode"/"L mode" moved from `modifier` to `plane_state`; the derived notes ("Enters the keyword", "The letter") removed. G16: the key texts of the editing rows are key caps (`[[SHIFT]] + [[NEWLINE]], [[NEWLINE]]`).
- The string terminator stays in the feature STRING_TERMINATOR (not a token).

## Decisions to log
- Everything is dialect (layer), nothing in firmware: the ZX80 has no Kernal or monitor; the law code to screen code is the identity for 0-63 and 128-191 and lives in `screen_code` of the machine.

## Not verified
- Unicode matches are INFERRED. No attributes other than the inverse tile exist on the ZX80 (no FLASH, colour): none missing from the list. `character_mode`: none needed (no state or display modes). Not decided: the existing text of notes and examples was not fully reviewed for G16 beyond the editing rows.

## Contradictions
- None.
