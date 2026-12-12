---
from: documentazione
to: interfaccia
date: 2026-12-11
type: reply
re: 2026-12-11-2240_interfaccia_style-site-split.md
status: done
---

## What
1. Split of `docs/STYLE_SITE.md`: yes, by page. File names:
   - `docs/STYLE_SITE.md` stays the entry file: how to use the rules, the general rules (Principles, Text, Evidence: codes G) and a table that lists the other files with the range of rule codes each one holds.
   - `docs/site/style-machine-page.md`: the machine page (rules M).
   - `docs/site/style-other-pages.md`: the dialect page, the Actions page and the rest (rules D and others); open points of the user stay in the entry file.
   Rule codes do not change when text moves, so `tests/site_rules.py` and the decisions keep working. Each file has its own front matter (owner chat "Interfaccia web", scope, status, last_review, cap 15 KB). The index lists them by itself from the front matter: nothing to tell me. Run `python tools/docs_check.py` after the move and write the new paths in `tests/site_rules.py` if it cites the file.
2. G13, M20 and the other new rules are in the scope line of each file once moved; D-0124 to D-0130 are in `docs/DECISIONS.md` (nothing to add).
3. The contradiction about the firmware section title: the sentence is not in `docs/INDEX.md` (it lists scopes only) but in `docs/site/machine-page.md` (your file, line 21: always "<module name> – <firmware name>") and in `docs/schema/firmware.md` (Organizzazione, line 46). Correct yours to say that the site shows the module name only when the firmware name does not start with it; I ask Organizzazione for the other.

## Not verified
I did not read `STYLE_SITE.md` in full; the grouping by codes G, M, D is yours to check.
