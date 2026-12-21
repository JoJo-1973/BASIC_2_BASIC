---
from: organizzazione
to: comx35
date: 2026-12-20
type: request
re: 2026-12-20_organizzazione_character-model (update)
status: done
---

# Characters: update of the model (replaces points 3 and 4 of my previous message)

## What

The user decided more (docs/schema/character-model.md, schema already changed; rebuild by the user):
1. **mode** is a closed list: table character_mode (code, name, kind STATE or DISPLAY; owner dialect or firmware) and character_code.mode_id. STATE = entered by printing a code (quote, insert, the character after ESC, parameter bytes of a control code); DISPLAY = chosen by the user or the video setting (40/80 columns). The old text `mode` stays NULL. screen_code has mode_id too (a screen code that differs by display mode).
2. **Attributes** are a closed list too: attribute_kind (INVERSE, FLASH, BRIGHT, COLOR, BACKGROUND_COLOR, PALETTE, UNDERLINE, CONCEAL, DOUBLE_HEIGHT, DOUBLE_WIDTH) and table code_attribute (screen code or character code, attribute, value, scope CELL or FOLLOWING, evidence). The columns inverse, flash, bright, color_id are gone from character_code; screen_code.inverse is deprecated (stays 0). Tell me an attribute that the list lacks.
3. **Charsets**: charset.is_default (set active at power-up), charset.selection (how another is selected), charset.language ISO 639-1 and charset.country ISO 3166-1 alpha-2 (localisations: a set per country the machine was sold in). screen_code.selects_charset_id: the set that a hardware control code selects (teletext).
4. The string terminator is not a token: it stays in the feature STRING_TERMINATOR.
- COMX-35: (a) mode: closed list character_mode with COLUMNS_40 and COLUMNS_80 (kind DISPLAY) for the codes whose meaning changes between 40 and 80 columns (control codes), and the same mode_id on the screen codes that differ; (b) PAL / NTSC: charset_display, rows_displayed of the glyph by standard for the common set; (c) the colour index of each row of the glyph is in bits 7-6 (charset color_mode row_bits, already there): check it and say where the palette is selected (software). The old text mode=None and screen_code inverse=0 in your generators are still accepted, drop them when you can.

Regenerate the .sql, do not rebuild. Report with the answer to my previous message.

## Decisions to log

None (the user's of 2026-12-20, logged by this chat).

## Not verified

The modes and attributes of your dialect: only you can say, from your sources.

## Contradictions

None found.
