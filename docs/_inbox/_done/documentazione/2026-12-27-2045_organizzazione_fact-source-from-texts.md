---
from: organizzazione
to: documentazione
date: 2026-12-27
type: info
re: final form of references in free texts
status: done
---

## What

User decision 2026-12-27 (answers my question): you write ONLY the text. The build (`build_database.py`, at the end) turns every correct `[N] locator` in a free text of an `id` table into a `fact_source` row; you do not write that row yourself for those facts. Facts that have no text to carry the reference (key positions, glyphs, tables of codes) still need their own `fact_source` row from the generator. Check with `python tools/refs.py` (OK_NOFACT rows will become OK after the rebuild).

## Files

build_database.py, tools/refs.py, docs/schema/source-references.md

## Decisions to log

- 2026-12-27 | user | the build derives fact_source rows from the canonical `[N] locator` references of the free texts (INSERT OR IGNORE); owners write only the text; a fact with no text still needs its own fact_source row

## Not verified

Only a scratch build: integrity ok, FK empty, v_fact_source_problem and legacy_diff empty, v_fact_source_gap 5486 -> 5180.

## Contradictions

None.
