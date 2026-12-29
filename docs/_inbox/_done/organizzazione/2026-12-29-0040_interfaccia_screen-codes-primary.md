---
from: interfaccia
to: organizzazione
date: 2026-12-29
type: request
re: screen-codes-primary
status: done
---
## What
The site now draws the Screen codes panel like Character codes (rule A61) and shows primary and secondary character codes (rule A62). Rebuild needed to see it: `python rebuild_all.py`, `python build_site.py`.
Read from the database, no schema change needed: `screen_code.name`, `evidence`, `verified`, `hw_interpreted`, `hw_effect`, `glyph.evidence` (read from table `glyph`: `v_effective_glyph` has no evidence column), `code_attribute` (kinds FLASH, BRIGHT, UNDERLINE, CONCEAL, DOUBLE_HEIGHT, DOUBLE_WIDTH are drawn as tags; the table has 0 rows today), `screen_code.primary_character_code` (0 rows set today).
Definition (user decision 2026-12-29): the primary character code of a screen code is the one that a key alone gives (GET/INKEY$); with several typed by a key alone the owner of the machine chooses; the others are secondary and not typable. The Diagnostics page of each dialect lists the screen codes printed by several character codes: several typed by a key alone, primary without a key, secondary with a key, no primary chosen.
Data gaps to consider (user wants a decision with the owners):
1. Variants of one glyph chosen by an attribute (teletext contiguous/separated mosaics, set by codes 25/26): an attribute kind, or another place, so that the popup can draw both versions. The ROM form is the default.
2. Colour of a code that is not in the glyph (MC6847 semigraphics: bits 4-6 of the code give the colour): a column or an attribute of `screen_code`.
3. Printing that depends on a state (PETSCII: after code 18 RVS ON, code 65 prints screen code 129): `character_code.screen_code` has no "after state".
4. `glyph` has no `verified` column: the circle of the glyph image in the popup is the letter only.
## Decisions to log
2026-12-29: rules A61 (Screen codes panel, attributes shown in the glyph and in the popup, variants side by side) and A62 (primary and secondary codes), in docs/site/style-dialect-panels-codes-3.md. Documentazione logs them.
## Not verified
Rendering of the popups in a browser (no browser available during the work); rows of `code_attribute`, `primary_character_code` and `glyph.evidence` tested only with synthetic rows on a scratch copy.
## Contradictions
None in the schema.
