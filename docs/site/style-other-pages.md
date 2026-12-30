---
owner: chat "Interfaccia web"
scope: standing style rules (A1-A3) of the Actions page and of the pages that are not the machine or the entry page (the entry page is in docs/site/style-entry-page.md); checked by tests/site_rules.py
status: stable
last_review: 2026-12-13
cap: 15 KB
---

# Style rules of the other pages (owner: chat "Interfaccia web")

The general rules (G, T, E) are in `docs/STYLE_SITE.md`.

## Actions page
- A1 Wide layout, compact rows, table in a box with its own scroll, sticky header row and first column.
- A2 Groups collapsible and closed at first; choosing a category opens its group; `#CODE` opens the group and highlights the row.
- A3 The only filter is the category menu; no dialect menu (2026-12-05: only the redesign of that day holds).

## Progress page (rule A75)

`progress.html`, linked from the footer. It tells how far the data are from the goal: every fact tested and verified; where no test is possible, read on a source and verified.

- Two views, "What is missing" and "What was done", switched by `static/progress.js` (both are shown without JavaScript).
- Facts are counted by `progress.py` (owner: Interfaccia): every row of a table with `evidence` and `verified` is one fact, reached from its dialect through the layer (`dialect_layer`), the entry, the form, or from its machine or firmware, by following the foreign keys. A fact of a shared layer is counted under every dialect that stacks it, so the rows of different dialects do not add up; the total counts each fact once.
- Area and nature (BEHAVIOUR, STATIC, DOCUMENT) of a table come from `fact_table`; without it the provisional dictionary `AREA_OF` is used.
- Ceiling of a fact: TESTED when the table is BEHAVIOUR and a machine that hosts the dialect has `test_means` EMULATOR, REAL_MACHINE or BOTH, MANUAL otherwise; lowered by `test_limit` (per table, per area or per entry: an entry limit also lowers the forms, parameters, errors and examples of that entry). A dialect takes the best ceiling among its machines; a machine-only fact takes the ceiling of its machine.
- Row of a system: bar inferred / manual / tested (width = share of the facts), counts, how many inferred and manual facts can reach TESTED. Open: table by area (inferred, manual, tested, verified) and the entries whose weakest fact is inferred (first 25, linked).
- Entry state: the weakest evidence of all its facts; verified only when all are.
- Check line: facts, attributed, unattributed (must be 0), unregistered tables (must be 0), machines with `test_means` not assessed.
- What was done: verified by system; facts tested above their ceiling (to check); history from `history/progress_history.csv`.
- Snapshot: every build of the real database writes the counts to `history/progress_history.csv` (columns date, scope D/M/E/T/U, system, area, state, verified, ceiling, count); rows of the same date are replaced; `--no-snapshot` skips it; a scratch database writes nothing.
- Test: `check_progress_page` (both views, bar widths, the check line, links) and `check_fact_tables` (no unregistered table, every fact counted once).
- Provisional until the user confirms `fact_table` and `test_means`. "All tables" and the diagnostics pages stay as they are until the user decides their replacement.

## Gaps page (rule A76)

The page `dialects/<CODE>-diagnostics.html` (the file name is kept) is shown as "Gaps". It lists what is missing, to verify or inconsistent in a dialect; how reliable the facts are is told by the Progress page (A75), linked at the top, and each dialect row of Progress links here.

- Sections: Open questions, Examples, Errors, Syntax, Features, Tables, Missing data (formerly "Gaps"). The Evidence section is gone (Progress replaces it), so the total falls by its count.
- Tables: only the tables to enter, partial or with no recorded state are listed, with a line "N of M tables of this dialect are complete" and a link to the panel "All tables" (rows of the table kinds and their states).
- The dialect page bar has "Gaps <count>" instead of "Diagnostics"; the button "All tables" is no longer in the bar (the panel stays: the table kinds without a panel of their own and the links of the Tables section open it). The machine page column is "Gaps".
- Test: the title check (M20) accepts "Gaps" as well as "Diagnostics"; checks A30, A35, A38 and A41 follow the columns added by A67-A72.

## Ready for your verification (rule A77)

A section of the Gaps page of each dialect (`#ready`) and a line in the row of the dialect or machine of the Progress page.

- A fact is ready when it has reached its ceiling (tested where a test is possible, read on a source where it is not) and `verified` is 0. A manual fact is ready only if it has a source in `fact_source`; an inferred fact is never listed by itself (the user decides them one by one, user decision 2026-12-30).
- The section lists the areas with the number of facts; each area opens the list of its rows (first 60), with the link to the entry or the page of the dialect and the numbers of the sources. The number is not part of the total of the Gaps page; the summary has a line under the table.
- `progress.py` keeps for each system and area the count and the first rows; `build_site.py` computes the result once for the build.
- Test: `check_ready_section` (the section exists, the areas add up, Progress shows the same number, it is not a row of the summary table).
- Who writes `verified = 1`: Organizzazione, on the request of the user (proposal sent 2026-12-30, to be settled in the process rules).

## Above ceiling (rule A78)

A section of the Gaps page of each dialect (`#above`, only when there is something to show), a warning line in the row of the dialect or machine of the Progress page and in its total.

- A fact is above its ceiling when its evidence is higher than the ceiling (TESTED where the ceiling is MANUAL or INFERRED, MANUAL where it is INFERRED; the ceiling is the one of table, area or entry, test_limit included). It is an anomaly to fix in the data, not progress: not counted in the total of the Gaps page, shown in the warning colour.
- The section lists the areas with the number; each area opens the first 60 facts with entry, evidence now and ceiling.
- `progress.py` keeps the count and the first rows for each system and area (`res["above"]`); `build_site.py` reads them with `above_lists`.
- Test: `check_above_section` (areas add up, Progress shows the same number).
