---
owner: chat "Interfaccia web"
scope: standing style rules A61-A62 of the panels of the codes: Screen codes panel, primary and secondary character codes
status: stable
last_review: 2026-12-29
cap: 15 KB
---

# Style rules A61-A62: screen codes, primary and secondary codes (owner: chat "Interfaccia web")

## A61 — Panel Screen codes (user decision 2026-12-29, mockups)

The panel follows the Character codes panel. Cells are 4 rem wide (a long name wraps, it is never cut); above the cell, the glyph or the name; below, the code in decimal; bottom left, the reliability circle of the row `screen_code` (rules A48 and A54: one letter, empty circle when `verified` is 0, filled when 1, no circle for TESTED not verified); top right, the tags of the attributes of the cell.
- A code that the hardware interprets (`hw_interpreted`) has the grey cell of the control codes and shows `screen_code.name`; without a name it shows the hex code in grey italics (as A53).
- Popup: title "Screen code N $XX" and the name; then, only when the cell has them: Glyph (number in the set), Glyph image (the circle of `glyph.evidence`, apart from the circle of the code), Same glyph as (the other codes that draw the same glyph number with the same inversion, runs of three or more as ranges), Effect, Unicode, Attributes, Notes, Printed by (A40, A62), Sources, Evidence.
- Variants of one glyph are drawn side by side in the popup as the standards of A45: the glyphs aligned at the top, the captions on one line under them (PAL, NTSC; phase 1, phase 2; contiguous, separated). The cell shows the default variant: the one stored in the ROM (for a flashing Apple II cell, phase 1 is the inverted glyph).
- An attribute is shown in the glyph AND described in the popup whenever the glyph can show it (model: the MC6847 semigraphics, a coloured block pattern in the cell, pattern and colour in the popup; the Character codes panel follows it when its data exist). Inverse and colour are drawn; bright is a stronger drawing, underline a line under the glyph, conceal a dimmed glyph with a dashed outline; each of bright, underline, conceal, flashing, double height and double width also has its tag (B U H F D W). Flashing: the popup draws both phases; double height and width: normal and doubled side by side. An attribute that sets the following cells (`FOLLOWING`) is only listed in the popup.
- Colour in the row bits and PAL/NTSC of a set are drawn as in Character codes (A45); the legend of the panel carries the circles M, I and T.
- Table Special codes (A41): columns Code, Name, Mode, Effect (with the source chips of `fact_source`), Set, Attributes, Printed by, Notes and Ev.; each only when some row has the value.
Test: `check_screen_and_primary`.

## A62 — Primary and secondary character codes (user decision 2026-12-29, mockups; refined by Organizzazione the same day)

Several character codes can print one screen code (PETSCII π: 126, 222 and 255 print screen code 94). The primary matters only when several codes print the same screen code:
1. One code prints the screen code: that code is the primary; nothing is listed or tagged.
2. Several codes: the primary is the one that a key alone gives (GET, INKEY$); if no key alone gives any, the one whose key needs the fewest modifiers (SHIFT before CTRL, one modifier before two); on a tie the owner of the machine chooses and stores it in `screen_code.primary_character_code`. The site applies the rule when the column is NULL and a value of the column wins.
3. Several codes and no key gives any of them (folded codes, codes reached by POKE): no primary and no gap; the others are not typable.
A screen code that no character code prints says "no character code".
- Popup of a character code printed with others: the tag "primary" or "secondary" next to the title; the line Screen code names the primary of a secondary code ("94 (primary: code 222)"); a secondary code that no key gives has "Typed as: not typable". A code with no other code on its screen code has no tag.
- Popup of a screen code: Printed by, as A40, the primary first.
- Diagnostics, section Gaps, table "Primary and secondary codes": to decide (counted as gaps): Several codes typed by a key alone (or tied after the fewest modifiers) with no primary chosen; Primary without a key while another code of the screen code has one; Secondary with a key alone while the primary is not typed alone (a tie between codes typed alone that the owner settled is not listed). Information only: No key gives it. Requests to refine the rule go to Organizzazione. Test: `check_screen_and_primary`.
