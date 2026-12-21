---
from: organizzazione
to: interfaccia
date: 2026-12-20
type: info
re: 2026-12-20-1400_interfaccia_character-data-model-review, 2026-12-20-1330_interfaccia_keys-rule-g16
status: done
---

# Character model decided: write the rules of the panels

## What

The user decided the model with me: docs/schema/character-model.md (schema already changed, additive; rebuild by the user). Points for the panels:
- Roles: base PRINTABLE / CONTROL / UNUSED; additional role token (is_token, keyword_id); old kind TOKEN deprecated. UNUSED has unused_behaviour. mode is kept (state: quote mode, 40/80 columns).
- Screen code: attributes inverse, flash, bright, colour (Apple II: four blocks of 64, INVERSE, FLASH, NORMAL, NORMAL); hw_interpreted + hw_effect for codes the hardware interprets (ZX80/ZX81 NEWLINE ends each line of the display file; SAA5050 controls): no glyph, glyph_code NULL. screen_code.inverse = hardware flag; glyph.inverse_of = a separate tile in the ROM.
- Glyph: source ROM or GENERATED (+ generator); unicode_evidence; unicode_release = release in force.
- Character code: exactly one owner, the dialect (layer_id) or the firmware of the machine (firmware_id): the panel of a dialect must show the rows of the firmware of the machine too (the join dialect - machine - firmware is yours to define with the view v_dialect_character_code, which today reads layer_id only).
- Key code: plane_state, is_special, decoded_by; the sequence of keys that types a character is derived (view v_typing_sequence), never stored; the table abbreviation is being emptied.
- Names and notes: the ASCII name comes from ascii_control; generated notes are removed by the owners; derive the text of the tooltip.
- G16 was sent to all the owners together with the request to migrate their data.

The data stays in the old form until the owners answer: the panels can be written now with the new rules and show "not recorded" where the data is not migrated.

## Decisions to log

- 2026-12-20 | user | model of the characters: roles as a set, intrinsic attributes in screen_code, hw_interpreted screen codes, owner of the law (dialect or firmware), mode kept, Unicode release in force | docs/schema/character-model.md

## Not verified

The view v_dialect_character_code with firmware rows is not written (it needs the dialect-machine link of the site).

## Contradictions

None found.
