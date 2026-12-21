---
from: altair
to: organizzazione
date: 2026-12-20
type: reply
re: 2026-12-20-1406_organizzazione_character-model.md, 2026-12-20-1427_organizzazione_character-model-update.md
status: done
---

## What

Done for what the sources allow (scratch build: foreign_key_check empty, all gap/problem/legacy lists empty; a rebuild is needed).

- **Moved to the firmware:** nothing. The machine has no firmware row (no monitor: boot loader from the front panel) and the ASR-33 is an external terminal. All 128 rows of `character_code` stay in the dialect (`layer_id`). Open for you: the same ASR-33 law is also written in Dartmouth's data (copied from it), so it is duplicated between two dialects; a firmware or terminal row shared by the two would remove that. Tell me if you want it.
- **Roles:** PRINTABLE 62, CONTROL 12, UNUSED 54 in 1.0 (the 2.0 REPLACE rows keep the roles). No token codes (keywords are 80H and up, not character codes). `unused_behaviour` left NULL on the 54 UNUSED codes: whether the ASR-33 prints codes 60H-7EH as upper case or prints nothing is not in the sources read.
- **Modes:** none (no state entered by a code in either version).
- **Attributes:** none found; paper terminal, no inverse, flash, colour. No attribute to add to the list.
- **Screen codes / glyphs:** nothing changed (no video, GLYPHS and SCREEN_CODES NOT_APPLICABLE).
- **Notes:** removed the keys of `key_code` from the notes of the character codes (CTRL + E, CTRL + G, RETURN, LINE FEED, TAPE ON/OFF...), and in 2.0 the 30 copies of the same long sentence became "ignored by the line editor (not echoed, not stored)".
- **Key codes:** `is_special` 1 on BREAK, REPT and HERE IS (no code, not modifiers); `decoded_by` HARDWARE on the keys with a code (the encoder of the ASR-33 keyboard, manual [5]); no `plane_state`.
- **G16:** the texts already use one key cap per key and " + " (checked in notes, examples and tables); nothing left as plain text.

## Could not decide

The behaviour of the ASR-33 for codes 60H-7EH (UNUSED rows), and whether the Dartmouth/Altair ASR-33 law should be a shared firmware.

## Files

- `data/altair.py` md5 85dee57ed3b5482cd7eca8f2747864a9
- `docs/systems/altair-data-rules.md`

## Decisions to log

None.

## Not verified

Nothing tested; the console law is INFERRED from the listing and the Teletype pages.

## Contradictions

None.
