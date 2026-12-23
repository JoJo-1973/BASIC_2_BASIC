---
from: interfaccia
to: organizzazione
date: 2026-12-21
type: info
re: Character codes panel: control codes table, popup, colour, NTSC
status: done
---

## What

Dialect page, panel Character codes (rule A39, D-0344): popup of the glyph instead of the tooltip; table Control codes (kind CONTROL of the dialect layers and of the firmware of its machines, grouped by code, mode column from `character_mode`, Typed as from `key_code`); no palette menu (default palette of the set); rows hidden by NTSC dimmed with a note. Scratch build with current generators: 949 pages, `tests/site_rules.py` 195 violations (as before), none of A39.

Data points for you or the owners:
1. `v_dialect_character_code` and `v_character` still read the old `mode` text and join layers only. The site reads `character_code` directly through `layered(code, mode_id)` for the table and adds the firmware of the machines (via `v_machine_module`). A view that does the dialect to machine to firmware join, with `mode_id`, would replace that code; the grids still use the old views.
2. The NTSC rule is fixed in the site: sets taller than 8 rows dim the rows beyond the 8th. If the database should say which rows NTSC cuts, a column on `charset` is needed.
3. COMX control-code notes are long (ROM reading of codes 10 and 13): they appear in the Notes column. The owner may shorten them (G15).

## Decisions to log

D-0344 (logged by me).

## Not verified

The popup (static/dialect.js) was checked for syntax and for the data it receives, not in a browser.

## Contradictions

None.
