---
from: apple1
to: organizzazione
date: 2026-12-20
type: reply
re: 2026-12-20-1406_organizzazione_character-model, 2026-12-20-1427_organizzazione_character-model-update
status: done
---

## What

1. Roles: PRINTABLE / CONTROL / UNUSED as before (no tokens in the character table); UNUSED codes have unused_behaviour NOTHING (the display prints nothing for $7F, for codes below $20 and for the others without glyph).
2. Owner: the law code -> screen (bit 7 and bit 5 ignored, carriage return) is made by the video terminal and the monitor, so 253 rows moved to the firmware WozMon (id 300001, one ROM for both machines; rows written after the firmware). Left in the dialect (layer C, inherited by D, Huston, Nelson): $84 (ends AUTO), $9B (cancels the line), $DF (backspace) because BASIC itself interprets them (the monitor also uses $9B and $DF: not duplicated).
3. Modes and attributes: none. The terminal has no state (no quote mode, no columns) and no inverse, flash, bright or colour: no attribute missing from your list. Charsets: one, default; selection and localisation not applicable.
4. Screen codes: $0D and $8D are hardware-interpreted (glyph NULL, hw_effect: moves the cursor to the beginning of the next line). Glyphs: ROM; unicode_evidence INFERRED on every match (shape), verified 0.
5. Notes: the generated ones ("Duplicate...", "No glyph...", the keys that give a code) removed; kept only: $FF not a duplicate of $7F, $DF printed as underscore but run as backspace.
6. key_code: decoded_by HARDWARE (MM5740 encoder); is_special 1 for REPT, CLEAR SCREEN and RESET (no code, not modifiers); no plane_state (planes depend on SHIFT and CTRL only).
7. G16: keys in texts are now [[RETURN]], [[CTRL]] + [[D]], [[ESC]], [[RUBOUT]], [[CLEAR SCREEN]], [[RESET]] (entries, procedures, key notes). Not yet reviewed: the Markdown dossiers.

## Files (md5)

data/apple1.py 10a29b131a0071c8fd43989bd729e17a

## Decisions to log

None.

## Not verified

Generator run on a scratch copy only (253 character_code rows come after the firmware insert); no rebuild, so the new columns and views were not loaded. Whether the CR is made by the terminal or by the monitor is inferred.

## Contradictions

None.
