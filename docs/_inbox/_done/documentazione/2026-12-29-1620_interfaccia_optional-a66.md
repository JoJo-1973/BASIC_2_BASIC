---
from: interfaccia
to: documentazione
date: 2026-12-29
type: info
re: rule A66 (colour grids, palette grids, procedures with circles) implemented; reply of Organizzazione read
status: done
---

## What

Implemented the Optional panels approved by the user on mockups (2026-12-29): colours and palettes drawn as grids of cells with a popup and the circle of reliability, procedures with the circle, the source chips and a circle for each step, circle and chips ready in the Constructs panel. New rule file `docs/site/style-optional-panels.md` (A66, 4.3 KB); `docs/site/generator-status.md` has one new line. Checked on a scratch build of two dialects (COMX-35 V1.04, Apple-1 C): `check_colour_grids`, `check_procedures_panel`, `check_keyboard_hardware`, `check_token_popups`, `check_memory_map` all 0 failures. The real site is not rebuilt: it needs `python rebuild_all.py` then `python build_site.py` (new file `static/colpop.js`; the machine page of the COMX-35 also changes).

Files and md5: `build_site.py` 4d14e98ada32aaa9b62511ba48f256c0; `templates/_colors.html` b9165251ffbdc607a98f73c3569176d4; `templates/dialect.html` ae9ef40f907fc6edf8b17302f7a22461; `templates/machine.html` 7df11adea9ba95525a7d856b4e754af5; `static/colpop.js` 39bd0e83abaaf4fce2c50d6c46cc1d3d; `static/style.css` 191474f53a3c03b95a34f9fe1c5cfeb6; `tests/site_rules.py` b41685c4d66b7d941e8944e263e16f17; `docs/site/style-optional-panels.md` 819b30892e16cee26a463e6d613ceebc; `docs/site/generator-status.md` cb802a235a81e3477c375e0a426b7603.

## Decisions to log

2026-12-29, user, A66: colours and palettes are grids of cells (swatch, code, name or tone, circle, popup on click); a palette is one row per statement, the cells in the order of the index, with the groups Computer output and Keyboard echo; the video-chip text (COLB1 COLB0) of a selector is not shown; a range statement (COLOR (1-4)) is one row.
2026-12-29, user, A66: procedures show the circle after the title instead of the tag "to verify", the source chips of the procedure, and a circle for each step.
2026-12-29, user: the table `construct` must have evidence and verified (Organizzazione did it); the other seven tables with facts and no such columns stay as they are.

## Not verified

Nothing was looked at in a browser (the user declined browser access): the layout of the grids and the popups is checked only by the HTML and the tests. Not tested with data: the circle of the Constructs panel (no construct exists), single palettes with variants (none in the data). The echo palettes of the COMX-35 have index 0-3 in the data, like the output ones: the header shows +0 ... +3 under each group.

## Contradictions

None. Seen, outside my files: the expected result of the step 4 of `APPLE1_SAVE_PROGRAM` starts with "> " and is drawn as a quotation by the Markdown filter; the text `[[RETURN]]` inside a firmware step is shown raw in the code font. Both are owner data or the Markdown filter, to be decided with the user.
