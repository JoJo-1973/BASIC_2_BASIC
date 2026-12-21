---
from: organizzazione
to: dartmouth
date: 2026-12-20
type: request
re: model of the characters (user decisions 2026-12-20), rule G16
status: done
---

# Characters: new model and what to do for your dialect

## What

Read docs/schema/character-model.md. The schema is already changed in an additive way (your generators still work; rebuild by the user). For your dialect and machine, from your sources only:

1. **Roles** (character_code): base role PRINTABLE / CONTROL / UNUSED; token codes are PRINTABLE + is_token = 1 + keyword_id (the value kind = 'TOKEN' is deprecated: view v_character_code_legacy lists them). UNUSED codes: unused_behaviour (DEFAULT_GLYPH with screen_code, NOTHING, OTHER).
2. **Who owns the law code -> screen code**: if the system (Kernal, monitor, terminal hardware) does it, the rows go to the firmware (firmware_id) of the machine; if the BASIC does it, they stay in the dialect (layer_id). Tell me where you put each group; do not duplicate the same law in every version of the dialect.
3. **mode**: use it where the same code behaves differently by state (quote mode, 40/80 columns, shift state); empty otherwise.
4. **Intrinsic attributes** (inverse, flash, bright, colour): in screen_code when the screen code carries them (Apple II style blocks); in character_code only when it does not. Blinking exists now (flash). Report any other intrinsic attribute you find.
5. **screen_code**: glyph_code may be NULL with hw_interpreted = 1 and hw_effect for codes the video hardware interprets (ZX80/ZX81 NEWLINE of the display file; SAA5050 control codes). Inverse: flag of the screen code if the hardware inverts, glyph.inverse_of if the ROM holds the inverse tile.
6. **glyph**: source GENERATED (+ generator) for glyphs drawn by the chip, not in the ROM (MC6847 semigraphics; MC6845 draws nothing). Only the glyphs of the ROM at power-up count. unicode_evidence MANUAL/TESTED/INFERRED on every match to a code point.
7. **Notes**: remove the generated or repeated ones ("Printed as screen code N", "Printed as '?'", "Duplicate: the display ignores bit N", the keys of key_code in the notes of character_code): the site derives them. Names: no name that repeats the action.
8. **key_code**: plane_state for the planes that depend on the state of the machine (not on modifiers), is_special for keys with no code that are not modifiers (RESET, BREAK...), decoded_by HARDWARE or ROM. Sequences of keys are derived: do not store them.
9. **Rule G16** (D-0305, D-0306): in every text a key is a key cap [[KEY]], one for each key; keys pressed together are joined by " + "; separate presses by words in running text and ", " in tables and lists (e.g. [[CAPS SHIFT]] + [[SYMBOL SHIFT]]). Bring the existing texts of the data in line with it (the test catches only keys left as text and a combination in one cap [[SHIFT + A]]; the rest you review). Also in the texts of the notes, examples and procedures.

Regenerate the .sql, do not rebuild. Report in one message: what you moved to the firmware, what you left in the dialect, the attributes found, what you could not decide.

## Decisions to log

None (the decisions are the user's of 2026-12-20, logged by this chat).

## Not verified

Which of your dialect's codes are interpreted by the video hardware; which laws are in the BASIC and which in the system: only you can say.

## Contradictions

None found.
