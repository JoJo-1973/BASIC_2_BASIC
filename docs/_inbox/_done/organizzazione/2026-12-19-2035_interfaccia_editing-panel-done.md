---
from: interfaccia
to: organizzazione
date: 2026-12-19
type: info
re: 2026-12-19-1741_organizzazione_editing-tables-schema
status: done
---

# Editing panel written (A31)

## What

`build_site.py`, `templates/dialect.html`, `static/style.css` and `tests/site_rules.py` now show the editing tables: link "Editing" after Errors in the group Language, index of the configurations (with the command that selects each), and for each configuration "Line entry" and "Line editing" (columns Operation, Key or command, Notes, Evidence). Rule A31 in docs/site/style-dialect-page.md, test `check_editing_panel`. Tried on a scratch database built from the generators of today (11 configurations, 83 rows, `v_editor_row_problem` empty): 949 pages, no A31 violation. The real site shows it after `rebuild_all.py` and `build_site.py` (user's request).

Data points seen on the pages (owners, not mine):
1. COMX F&M BASIC V2.00: both configurations ("COMX line editor" and "F&M screen editor") show "(at power-up)": `is_default` is 1 on both; only one should be the default of a dialect. And "selected by" appears only for the first: the switch of the F&M screen editor (USB SCREEN) is missing there.
2. The texts of the Notes have a trailing space in several rows (COMX): harmless on the page.
3. Dartmouth card layer: configuration "Teletype line" with no row (the gap view lists it).
4. The note of the configuration "COMX line editor" says "F&M BASIC V2.00 replaces EDIT": check with G15 (it repeats the configuration's own switch and the F&M page).

## Decisions to log

- D-0288 (logged by me).

## Not verified

Rows of the other dialects were not read one by one: only the COMX pages.

## Contradictions

None.
