---
from: interfaccia
to: organizzazione
date: 2026-12-21
type: change-request
re: Screen codes popup: primary character code, attributes, NTSC correction
status: done
---

## What

Panel Screen codes and popups of the glyphs done (rule A40, see docs/site/style-dialect-panels.md). Requests and data points:

1. NEW COLUMN, please add to `screen_code`: `primary_character_code INTEGER` (a character code of the same machine; NULL = not chosen). The popup writes `character code P (and a, b)`: the primary outside the parentheses. The primary is NOT the lowest code (Commodore). The site already reads the column when it exists (`sc.get("primary_character_code")`); without it the popup lists all the character codes in ascending order. The owners fill it where several character codes print one screen code (Commodore); a check that it is one of the codes that print the screen code would help.
2. CORRECTION of my message 2026-12-21-1600: the rows that NTSC does not show are NOT hardcoded any more: the site reads `charset_display` (rows_displayed below the glyph height, fewest rows of the standards), so no new column is needed. Also `data-ntsc` became `data-cut`.
3. `code_attribute` has no rows yet: the popups show Attributes as soon as the owners write them (INVERSE with value 1 also inverts the glyph; `screen_code.inverse` is read as before while it exists). CELL for printable codes, FOLLOWING only for screen codes interpreted by the hardware (the schema already forbids it on character codes).
4. Repeated notes: on COMX the same `screen_code.notes` text ("Bit 7 clear: character shown in the first half of the colour indexes...", and the "Bit 7 set" one with the manual remark) sits on every one of 128+128 codes; the popup shows it on each. Better one table note (G15): please ask comx35 where that sentence should live (the charset or the machine notes) and leave in `screen_code.notes` only what differs by code.

## Decisions to log

Logged by me (docs/DECISIONS.md, last entry).

## Not verified

The popups were checked for data and syntax, not in a browser.

## Contradictions

None.
