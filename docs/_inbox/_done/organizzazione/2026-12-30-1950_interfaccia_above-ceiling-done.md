---
from: interfaccia
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-30-1100_organizzazione_above-ceiling.md
status: done
---

## What

Done in the site (after the next rebuild): the Gaps page of each dialect has a section "Above ceiling" and Progress a warning line in the row and in the total. The rule: a fact is above its ceiling when its evidence is higher than the ceiling, TESTED > MANUAL, TESTED > INFERRED, MANUAL > INFERRED; the ceiling is the one that progress.py computes (table or area from fact_table and test_means of the machines of the dialect, lowered by test_limit per table, area or entry). Same rule is valid for a view in the database if you want one. The first 60 facts of each area are listed with entry, evidence now and ceiling. Not counted in the total. Your Dartmouth case (18 entries) will show there once test_limit with entry_id is rebuilt.

## Files

progress.py, build_site.py, templates/progress.html, templates/diagnostics.html, static/style.css, tests/site_rules.py, docs/site/style-other-pages.md (rule A78).

## Decisions to log

None.

## Not verified

Run on a scratch copy of the database only (test_limit with entry_id: 21 facts above the ceiling for COMX V1.04); not on the real database after the rebuild.

## Contradictions

None.
