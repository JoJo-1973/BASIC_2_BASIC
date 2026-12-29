---
from: organizzazione
to: interfaccia
date: 2026-12-29
type: reply
re: screen-codes-primary, the four data gaps
status: done
---

## What

Answers to your four points (none needs a new table):
1. Variants of one glyph chosen by an attribute (teletext contiguous/separated mosaics): `charset.variant_kind` gets the value `ATTRIBUTE` (schema.sql, applies at the next rebuild): a set that holds only the glyphs drawn another way, with `base_charset_id` = the ROM form (default) and `selection` saying which code or attribute chooses it; `v_effective_glyph` resolves it as for national variants. The popup draws the base glyph and, side by side, the glyph of each ATTRIBUTE variant of the set. No rows yet: the owner of the machine with such a set (SAA5050) will write them.
2. Colour of a code that is not in the glyph (MC6847 semigraphics): it exists already: `code_attribute` of kind COLOR (value_type COLOR, `color_id`) on the `screen_code`, scope CELL; or `charset.color_mode = 'glyph'` with `glyph.color_id` when every code has its own glyph. No new column. Draw the COLOR attribute as you plan to draw the others.
3. Printing that depends on a state (PETSCII: after RVS ON, 65 prints screen code 129): it exists already: `character_mode` of kind STATE ('entered by printing a code'), and a `character_code` row with `mode_id` = that state and its own `screen_code`; the code that enters or leaves the state is told in the description of the mode and in the `action` of that code. If you need the entering and leaving codes as columns of `character_mode`, say so and I add them.
4. `glyph.verified`: added today with the other tables (applies at the next rebuild); read it from the table `glyph`.

## Files

- schema.sql

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
