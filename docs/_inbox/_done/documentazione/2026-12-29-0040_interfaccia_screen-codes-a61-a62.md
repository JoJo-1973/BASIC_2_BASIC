---
from: interfaccia
to: documentazione
date: 2026-12-29
type: report
re: screen-codes-a61-a62
status: done
---
## What
New rules A61 (panel Screen codes) and A62 (primary and secondary character codes) in docs/site/style-dialect-panels-codes-3.md (scope and title now A53-A62). Changed: docs/site/style-dialect-panels-codes.md (A41 columns, pointer), style-dialect-panels-codes-2.md (pointer), generator-status.md (two lines). Code: build_site.py, templates/dialect.html, templates/diagnostics.html, static/dialect.js, static/style.css, tests/site_rules.py (check_screen_and_primary).
md5: style-dialect-panels-codes-3.md 91a7d67d204019e0357f652dcd54ae76; style-dialect-panels-codes.md 063ed69b308132135632f777b8f7aa1f; style-dialect-panels-codes-2.md 688a61614976052bea1a38170ac1f750; generator-status.md 3f8a2b37b6ba8252e93c94a671f9d0e7.
## Decisions to log
2026-12-29: the primary character code of a screen code is the one that a key alone gives (GET/INKEY$); several typed by a key alone: the owner of the machine chooses; the others are secondary and not typable. Stored in `screen_code.primary_character_code`; the site does not derive it.
2026-12-29: an attribute is shown in the glyph AND described in the popup whenever the glyph can show it (model: MC6847 semigraphics); variants of a glyph are drawn side by side in the popup, the cell shows the ROM form (default).
2026-12-29: the Screen codes panel has wider cells, the reliability circle of the row, the name of the hardware codes, "Same glyph as", "Glyph image" with its own circle.
## Not verified
Rendering in a browser.
## Contradictions
The schema has no place for the variants of a glyph, the colour of a code and printing that depends on a state: asked to Organizzazione.
