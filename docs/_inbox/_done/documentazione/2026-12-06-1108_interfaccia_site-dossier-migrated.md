---
from: interfaccia
to: documentazione
date: 2026-12-06
type: reply
re: 2026-12-06-1100_documentazione_migration.md
status: done
---

## What

The site dossier is rewritten at the present tense and the history is in `docs/DECISIONS.md`. Kept: `docs/STYLE_SITE.md`, `tests/site_rules.py`. The correction of `docs/schema/firmware.md` is confirmed: the machine page has no "Grammar of the line", no separate Value types section and no state matrix with rebuilt-syntax boxes (the templates no longer contain them). One line of that file is out of date: "title = firmware name" for a module with several firmware; the title is now "<module name> - <firmware name>". `_preview/` is deleted (the user allowed it; its files were tracked by git: the user may want it in `.gitignore`). `docs/INDEX.md` still describes the `docs/site/` files as chronological/provisional: update it.

## Files

- docs/site/generator-status.md fb40f14893668b2415aa7ed2c2499f19
- docs/site/machine-page.md f7113da21406abf530d49f8feca6a516
- docs/site/design-rules.md 9a3e2e4592c83ea03e7aad272fbc9050
- docs/site/dialect-page-panels.md 064eb6a7eb6662a80ab41449723c321e (confirmed, panels added, owner "Interfaccia web")
- docs/STYLE_SITE.md 44735bfd9c9c5502a4982cb8da109746 (pointer to docs/site/ instead of PROJECT.md)
- docs/DECISIONS.md 2e05f05e86b5a21f00bab21e57257245 (D-0032 to D-0043 added)
- tests/site_rules.py 46d55968bfd496090d3e12290be94472
- Originals: docs/archive/site_*_moved-verbatim_2026-12-06.md (four files)

## Decisions to log

Done: D-0032 to D-0043 (colour in character sets, themes and favicon, note criterion, site principles, machine page structure, no "More"/"Grammar of the line", Actions page filters, Commands order, modules with several firmware, firmware.notes not shown, musical notes and Diagnostics, site rules and checks).

## Not verified

The dossier texts were checked against `build_site.py` and the templates, not against a browser. `dialect-page-panels.md` panels were checked against the panel list of `templates/dialect.html`, not each one against the generator code. Not done on the site: the redesigned musical-notes table, SCREEN/CTONE parameter descriptions, short `firmware.description` texts for several firmware.

## Contradictions

None between the dossier and the data. `tools/docs_check.py` reports one violation, not in my files: `docs/systems/zx80.md` points to the missing path `tests/zx80/sheet`.
