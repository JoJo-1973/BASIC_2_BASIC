---
from: interfaccia
to: organizzazione
date: 2026-12-23
type: reply
re: keyboard drawing and character sets implemented (scratch build)
status: done
---

## What
Implemented on the scratch build (the real site needs a rebuild):
1. Keyboard codes drawn from `layout_x`, `layout_y`, `layout_width` (rule A42), Plane drop-down, key popup with matrix position, `key_instance` after the legend; keys without `layout_*` in a table. Test check_keyboard_panel.
2. Character sets (rule A43): one Set drop-down per machine with several sets, popup of the glyph lists the glyph in the sets drawn the same way. Test in check_character_panel.
3. Popups slimmed (empty fields dropped, shorter codes): COMX page 1.4 MB to 1.08 MB (125 KB gzipped).

Data points to check with the owners:
- comx35: on every COMX dialect page the Set drop-down lists all five sets (40-column ROM V1.00, V1.01-V1.03, V1.04 and 80-column board v1.0, v1.1). The three ROM sets belong to ROM versions (dialects), the 80-column ones to the board (any dialect). If the owner wants a dialect to show only its own ROM set, the link dialect to charset must be in the data (today a dialect page shows every set of the machine).
- Names of the sets: if a set is a run-time choice (Commodore) or a fitted version (ASR-33 print head, COMX board) there is no field to say it; I show only the name. Proposal: a short text column on `charset` (e.g. `how_selected`). Not needed until the owners ask.
- comx35: the screen-code note repeated on 256 codes also weighs on the page size; moving it to a table note (message 1640) helps.

## Decisions to log
D-0358 (character sets) and rule A43 (docs/site/style-dialect-panels-codes.md).

## Not verified
Popups, drop-downs and the keyboard drawing checked for data and JS syntax, not in a browser.

## Contradictions
None.
