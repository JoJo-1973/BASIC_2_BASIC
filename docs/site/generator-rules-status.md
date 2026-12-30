---
owner: chat "Interfaccia web"
scope: the per-panel and per-page notes of the site generator (what each rule A54-A76 builds and how it was checked); the generator itself is in generator-status.md
status: draft
last_review: 2026-12-29
cap: 15 KB
---

# Site generator: notes by rule (owner: chat "Interfaccia web")

The generator, the pages and the evidence marks are in `docs/site/generator-status.md`; the standing rules and their checks in `docs/STYLE_SITE.md` and `tests/site_rules.py`.

- A token that exists but does nothing (`SYS_NO_EFFECT`) is never an equivalence: it is left out of the action cover, of "No equivalent in" and of the translator; the entry shows its note under "Effect"; the dialect page has the panel "Tokens with no effect".
- The ASCII control names (`ascii_control`, on `code & $7F`) appear as the label of control cells and as a small label under other codes only for machines whose `char_encoding` is ASCII or ASCII_BIT7.
- Every table is optional: without the table or column in the database the page is as before.
- Screen codes (A61) draw the phases of flashing in the popup, the COLOR attribute as the colour of the glyph and the circle of `glyph.verified` (read when the column exists); the popups of double height and width (normal and doubled), of contiguous and separated mosaics, and the mosaic and colour drawing of the MC6847 semigraphics are not drawn yet: the schema has no data for them (no variant attribute, no colour of the code).
- Primary and secondary codes (A62): `screen_code.primary_character_code` when set, else the rule of A62 applied to the key rows (`pick_primary` in `build_site.py`); the Diagnostics table lists the codes to settle.
- Not drawn yet, until the rows exist: the glyphs of a `charset` of variant kind ATTRIBUTE (SAA5050 mosaics), side by side with the base glyph in the popup, and the printing in a STATE mode (PETSCII RVS ON) in the line Printed by.
- Keyboard codes (rule A63): View menu with the hardware view first (scan code large, matrix X,Y small, "no code" style), circles in the cells and the popup lines, drawing line (`layout_evidence`/`layout_notes`), Keys-without-a-drawing table with Hardware and Ev. columns. Reads the table `keyboard_no_key`, `keyboard.hw_code_format` and `keyboard.hw_xy_notes` (schema of 2026-12-29; rebuild needed). Release and repeat events are not described (user decision). Not tested in a browser; scratch build of Apple-1 and ZX80 pages passes `check_keyboard_hardware`.
- Token codes (rule A64): popup per cell (one block per use, Also, notes, sources), reliability circles, x n top right, no tooltip. Scratch build of Apple-1 C and COMX-35 V1.04 passes `check_token_popups`; not tested in a browser.
- Memory panels (rule A65): map of the areas from the pointers (open limits, gaps, unknown position), pointer addresses in hex and decimal, source chips on pointers, layout fields and structures. Scratch build of ZX80, Apple-1 C, Altair 2.0 and FX-700P passes `check_memory_map`; not tested in a browser.
- Colours, palettes and procedures (rule A66, `docs/site/style-optional-panels.md`): colour groups and palette rows drawn as grids of cells (`button.cc`) with the circle and a popup (`static/colpop.js`, loaded by the dialect and the machine pages); procedures with the circle, the source chips and a circle for each step; `check_colour_grids` checks them. Needs `fact_source` rows for `color`, `palette` and `procedure` to show chips.
- Language panels (rules A67-A69, `docs/site/style-language-panels.md`): Layers (gap `missing`, circle and chips ready for when `layer` has evidence), Features (summary line `ev_summary`, no tag "to verify" beside the values), Keywords (circle, chips and a popup on the row, `keyword_popups`), Operators (A70: a circle for each operator, column Source, popup on the row, associativity in words), Data types (A71: circle, summary line, column Source, popup on the row); checks `check_layers_gaps`, `check_ev_summary`, `check_keyword_rows`, `check_operator_rows`, `check_datatype_rows`; Errors (A72: circle, summary line, column Source, popup with the first five entries that raise the error), `check_error_rows`. The Language group is done. Optional panels: Musical notes (A73, `check_music_notes`). Marks of the links to the actions and the long name in the popup of the codes (A74, `check_action_marks`). The DRAW/PLAY panels wait for the data; All tables and Diagnostics will be one new page.
- Progress page (rule A75, `docs/site/style-other-pages.md`): `progress.html` from `progress.py`, ceiling from `fact_table`, `machine.test_means`, `test_limit` (read when the tables exist); snapshot per build in `history/progress_history.csv`; checks `check_progress_page`, `check_fact_tables`. Scratch build on a copy with the new tables passes; not seen in a browser. Provisional until the user confirms the classification of the tables.
- Gaps page (rule A76): the Diagnostics page is shown as Gaps, without the Evidence section, with the count of complete tables; the bar of the dialect page has Gaps; the button All tables is removed from the bar (panel kept). Scratch build of COMX V1.04 and Apple-1 C: total 447 open items for COMX V1.04. The full run of `tests/site_rules.py` still shows old checks that do not follow the columns of rules A67-A74 (to be updated).

- A77 Ready for your verification: section #ready of the Gaps page and line in Progress; manual facts need a source in fact_source, inferred never listed alone; not counted in the total; check_ready_section (scratch build only, real site not rebuilt).

- A78 Above ceiling: section #above of the Gaps page, warning line in Progress; evidence higher than the ceiling is an anomaly, not counted in the total; check_above_section (scratch build only).

- Accepted gaps (user, 2026-12-30): A11 for 11 Dartmouth entries (apos 200073, DET 200078, FNEND 200072, MAT-PRINT 200047 and 200104, NUM 200077, PAGE 200102, RANDOMIZE 200069, RESTORE 200044 and 200066, RND 200074): the manuals name no error; the check keeps reporting them; Dartmouth records errors if the Card BASIC appendix names some. G13 (year of the COMX Expansion Box Manual): accepted until a source gives it.
