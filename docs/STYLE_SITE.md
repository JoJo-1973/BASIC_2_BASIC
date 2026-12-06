---
owner: chat "Interfaccia web"
scope: standing style rules of the site, one per line with code and date; checked by tests/site_rules.py
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# Style rules of the site (owner: chat "Interfaccia web")

Read this file before every change to `build_site.py`, `templates/`, `static/`. After every build run
`python tests/site_rules.py` (on the scratch copy) and fix every violation before reporting. Each complaint of the user becomes
a rule here AND a check in `tests/site_rules.py` in the same turn. Newer decisions beat older ones; the date is the decision.
The explanations are in `docs/site/` (machine-page, generator-status, design-rules, dialect-page-panels); the history is in `docs/DECISIONS.md`.

## Principles
- G1 The site is a reference work: clear, readable, standardized. The same kind of information has the same form in every
  dialect and every machine (2026-12-05).
- G2 Never add a section, button, column or table that was not agreed. When in doubt, ask or make a mock-up first (2026-12-05).
- G3 Follow the approved mock-up (`docs/mockups/`). The user describes problems in words, not screenshots: re-check against
  the mock-up yourself before reporting.
- G4 Do not rebuild the real database or site. Edit files, test on the scratch copy, tell the user which command to run
  (`python build_site.py` or `python rebuild_all.py`).
- G5 All texts of the site, DB and code are in English; unverified facts are marked, never guessed.

## Text
- T1 Never a "More" button or any collapsed part of a description. Descriptions show the first sentences only, the rest is
  not shown on that page (2026-12-05).
- T2 Descriptions use the full width of the page; no max-width on `.readable`.
- T3 Long free text is Markdown (filters `md`, `mdi`, `readable`); no raw HTML.
- T4 Notes in tables follow the note criterion (NOTE_SHARE = 0.25, NOTE_MIN_ROWS = 5) on every table of the site.

## Machine page
- M1 Order: BASIC information (always open), Dialects, firmware sections, Colours, Palettes. Everything else starts closed.
- M2 Firmware sections: system firmware (MONITOR, OPERATING_SYSTEM, LOADER) first, then modules in slot order, then the
  peripherals they connect. A module with several firmware has one section for each, titled "<module name> – <firmware name>" (2026-12-05).
- M3 Every firmware section has exactly the sub-sections Description, UI, General syntax, Commands, in this order. An empty one
  shows the text "None".
- M4 Description: first sentences of the description (never `firmware.notes` as a whole: what matters in the notes must become
  structured data, shown in its table; decision 2026-12-05), connection facts (connected to, requires, enables the dialect), the
  ROM/memory map as a small table (Range, Content; also non-contiguous blocks).
- M5 UI: one paragraph (prompt, buffer, overflow), table Key | Effect (key names, no codes), one paragraph for the error effect.
  No other tables; the one-off tables of a layer are not shown on the machine page.
- M6 General syntax: what a line is, table Values (Type | Form | Rule), table Special characters (only for firmware with a
  parsing mode), table State, matrix commands/state, and the table "Calls that run no command" when the firmware has some.
  No "Grammar of the line" section (removed 2026-12-05).
- M7 Commands table: Command (evidence mark beside the name) | Syntax | Description | Action. No Ev. column, no rebuilt-syntax
  boxes. Syntax column never wraps and lists every way to run the command, one per line. Action only when the firmware is not
  a MONITOR and some command has an action; several actions one under the other.
- M8 Order of the commands of a firmware with access modes: first those reached with CARD (by number), then those reached with
  CALL (@C040,n) and not with CARD (by n), then CALL-only (by address), then commands with no access (2026-12-05).
- M9 Moved to Diagnostics (section "Machine data"): Unicode coverage, hardware table states, one-off machine tables, colour
  attributes. Musical notes stay on the dialect page (confirmed by the user, 2026-12-05).
- M10 Colours: one table per `color.group_name`; luminance with 0.299/0.587/0.114; above 256 colours only the rule. Palettes:
  one table for output and keyboard echo with the same selector; variants are extra columns of the base row.

## Actions page
- A1 Wide layout, compact rows, table in a box with its own scroll, sticky header row and first column.
- A2 Groups collapsible and closed at first; choosing a category opens its group; `#CODE` opens the group and highlights the row.
- A3 The only filter is the category menu; no dialect menu (2026-12-05: only the redesign of that day holds).

## Evidence
- E1 Marks: I (inferred, red), M (manual, outlined), small check (tested), nothing = unknown; shown next to the fact, never as
  a separate Ev. column on the machine page (the dialect memory tables keep their Ev. column).

## Open points (to decide with the user)
- None.
