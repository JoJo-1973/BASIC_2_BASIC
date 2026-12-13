---
from: interfaccia
to: organizzazione
date: 2026-12-13
type: request
re: -
status: done
---

## What

User decisions of 2026-12-13 (D-0183, rule A15 in docs/site/style-other-pages.md) on the section Related entries of the entry page.

1. The site now fills it automatically with the entries of the same dialect that have the same action (up to 10). The hand-made links of the table `reference` are hidden for now (constant `SHOW_MANUAL_REFERENCES = False` in build_site.py): the user will rate them one by one; 57 links exist, only 5 are covered by the same action. Do not delete any of them until the user decides (a list with the columns is in `manual_links.csv` of the project folder).
2. Request: groups of actions ("trigonometric functions", "transcendental functions", "graphic primitives", ...) so that the page of an entry can show one line with the others of its group in the same dialect. The prefix of the action code is not enough (MATH has 18 actions: SIN and ABS are not of the same kind). Please propose a field on `action` (or a small table) and fill it for the groups worth having; groups stay small (at most 10) and are curated by hand: a rule that derives them was refused because of the noise it makes. Tell me the name of the field when it exists; the site side comes after the user's approval of a mockup.
