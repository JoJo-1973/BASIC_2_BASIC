---
owner: chat "Interfaccia web"
scope: standing style rules (A) of the Actions page and of the pages that are not the machine page; checked by tests/site_rules.py
status: stable
last_review: 2026-12-11
cap: 15 KB
---

# Style rules of the other pages (owner: chat "Interfaccia web")

The general rules (G, T, E) are in `docs/STYLE_SITE.md`.

## Actions page
- A1 Wide layout, compact rows, table in a box with its own scroll, sticky header row and first column.
- A2 Groups collapsible and closed at first; choosing a category opens its group; `#CODE` opens the group and highlights the row.
- A3 The only filter is the category menu; no dialect menu (2026-12-05: only the redesign of that day holds).
- A4 Near equivalences (same `action.family`, different action: the same operation on another device) are shown on the entry page and in the translator after the exact equivalents, with the note "the device changes". Deprecated actions (`action.deprecated`) are not shown or marked: they are deleted when the migration is done (user decision, 2026-12-12).

