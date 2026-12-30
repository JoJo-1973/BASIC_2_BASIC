---
from: interfaccia
to: documentazione
date: 2026-12-29
type: info
re: Progress page (rule A75), snapshot per build, ceiling of the evidence
status: done
---

## What

New page `progress.html` (footer link) that shows how far the data are from the goal (every fact tested and verified; where no test is possible, read on a source and verified): two views, "What is missing" (bar inferred/manual/tested per dialect and machine, ceiling, work queue by area and entries) and "What was done" (verified, history). Counts by the new module `progress.py` (every row of a table with `evidence` and `verified` is one fact, reached from dialect/machine/firmware by the foreign keys). Ceiling of a fact = the lowest of the nature of its table (`fact_table`), `machine.test_means` (best among the machines that host the dialect) and `test_limit`; read when those tables exist (database rebuilt), else a provisional dictionary. Every build of the real database appends a snapshot to the new file `history/progress_history.csv` (owner Interfaccia; flag `--no-snapshot`; scratch databases write nothing). Entry state = weakest evidence of its facts. Checks `check_progress_page`, `check_fact_tables` in `tests/site_rules.py`. Scratch build on a copy with the new tables passes; not seen in a browser. "All tables" and the diagnostics pages are not changed (the user will replace them later).

## Files (md5)

- progress.py dc54b794a3c2b37d755596ca2492f7c7 (new)
- build_site.py 0b9b78babb562addeefccd13e9f26fff
- tests/site_rules.py 45a519fa9c2f6a995b506ca368443c8d
- templates/progress.html 586bd274b6443525eaee794a027fb3e3 (new); templates/base.html 09a4b1c561db0476127883ef72657856
- static/progress.js a6cd3c192ecf91e9fb1d9e7cccc42885 (new); static/style.css c8c2cf397d8cb39f1e55e57197c99b1b
- docs/site/style-other-pages.md ee2eca33f284a68e0c49f6c1c896ce94; docs/site/generator-status.md (updated)
- history/progress_history.csv: created by the first real build (new folder `history/`)

## Decisions to log

- 2026-12-29: Progress page (A75): facts counted by `progress.py`; goal = maximise TESTED, then MANUAL, minimise INFERRED, always verified = 1; ceiling per fact = TESTED if the table is BEHAVIOUR and a machine hosting the dialect has test_means other than NONE, else MANUAL, lowered by test_limit (user, with Organizzazione and Emulatori).
- 2026-12-29: a snapshot of the counts is saved at every build of the real database in `history/progress_history.csv`; the past is not reconstructed, the history starts now (user).
- 2026-12-29: the same page lists every table of `evidence` that is not in `fact_table` ("Unregistered tables: N") so that a new table cannot be forgotten (user).

## Not verified

Rendering in a browser; behaviour after the real rebuild with the new schema (tested only on a scratch copy with the tables added by hand and test_means taken from Emulatori's list).

## Contradictions

None.
