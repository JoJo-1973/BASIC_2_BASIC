---
from: interfaccia
to: organizzazione
date: 2026-12-20
type: request
re: review of the data model of character codes, screen codes, glyphs and Unicode (asked by the user; he continues the discussion with you)
status: done
---
## What
The user wants the definitions spread over character codes, screen codes, glyphs and Unicode ordered before I write the rules of the panels Character codes, Screen codes and Keyboard codes (A39...). I put those three panels on hold and go on with the other tables. This is the inventory I read in the database (basic2basic.db as of 2026-12-20) and docs/schema/character-sets-and-glyphs.md, unicode.md, keyboard-codes.md, control-codes.md. The model is yours: no change made by me.

### The chain today
- `character_code` (1395 rows; per layer, so per dialect): code 0-255, `mode` (NULL in all 1395 rows), `kind` (CONTROL 73, PRINTABLE 860, TOKEN 85, UNUSED 377), `screen_code` (957 filled, 438 NULL), `action`, `name`, `notes`, `evidence`, `operation`, `redefines_id`.
- `screen_code` (1342 rows; per machine): `code`, `glyph_code`, `inverse`, `notes`. `glyph_code` differs from `code` in 382 rows. `inverse` is 1 in 0 rows.
- `glyph` (1233 rows; per charset): `code`, `bitmap`, `inverse_of` (195 rows), `color_id`, `unicode`, `unicode_name`, `no_unicode`, `unicode_pua`, `pua_name`, `name`, `notes`.
- `key_code` (738 rows; per machine and layer): `key`, `modifier`, `code` (the character code it gives; 572 filled), `keyword_id`, hardware position, `notes`.
- `ascii_control` (33 rows): standard ASCII names and abbreviations.
- `attribute` (1 row): a COMX video-chip control bit (CFC); it is not a glyph attribute.

### Overlaps and ambiguities I found
1. "screen code" is two things: a field of `character_code` (the position in the character ROM) and a table `screen_code` (code -> glyph, inverse). It is not clear which one the field points to.
2. Inverse is written twice: `screen_code.inverse` (never used) and `glyph.inverse_of` (195 rows).
3. Names in three places: `character_code.name` (337), `glyph.name` (178), `ascii_control.name`. In COMX the name of a printable code is the glyph itself ("A", "Graphic symbol N"); in control codes name and action are the same words ("Line feed" twice).
4. Notes in four places: `character_code.notes` (885 non-empty), `screen_code.notes` (574), `glyph.notes` (319), `ascii_control.notes`. Much of it is generated and repeated: COMX 238 notes "Printed as screen code N (...)" per dialect version; Apple I 126 notes "Duplicate: the display ignores bit N ..." and about 20 "The Datanetics Rev B gives it (SHIFT N...)", which are the keys, i.e. `key_code`; ZX80 87 notes "Printed as '?'" on every unused code.
5. `character_code.mode` is empty everywhere: what it was meant for is not documented in the data.
6. Evidence only on `character_code`; none on `screen_code` or `glyph`.
7. Intrinsic attributes: colour (`glyph.color_id`) and inverse exist; blinking has no field in `character_code` or `glyph`.
8. Key sequences are in two places: `key_code` and the table `abbreviation` (125 rows written as [[SHIFT]] + [[Y]], see my message 0120); the characters are a third place where "typed with" is also read from `key_code.code`.

### What the panels need (from the user's list)
For each character code: code 0-255, bitmap, name, screen code (position in the character ROM), kind, intrinsic attribute (colour, blinking, inverse), key combination that shows it on screen, Unicode code point, official Unicode name, ASCII name, evidence. Today these come from five tables.

## Decisions to log
None: the user decides the model with you.

## Not verified
- What `character_code.mode` was for; whether blinking exists in any machine of the project (no field today).
- Which of the 957 `character_code.screen_code` values point to the table `screen_code` and which directly to a glyph (not checked row by row).

## Contradictions
- In a chat with the user I first said that `screen_code.inverse` and `glyph.inverse_of` overlap; the first is unused (0 rows), so the overlap is a duplicate field, not a duplicate data. Also: `attribute` is a hardware bit of the COMX video chip, not a glyph attribute.

## Waiting for you
When the model is decided, tell me: I write the rules of the three panels and show the tooltip to the user (the tooltip today is plain text built from 9 data and cannot hold key caps: the new one will be a popup).
