---
from: organizzazione
to: documentazione
date: 2026-12-29
type: info
re: fact_table paths and build checks
status: done
---

## What

`fact_table` has `reaches`, `parent_table`, `parent_column`, `notes`; new view `v_evidence_verified_gap`; `build_database.py` now stops when `v_evidence_verified_gap` or `v_fact_table_gap` is not empty. Please document and log.

## Files

schema.sql md5 c1bdb6d0ee97ee76dc344ff7e14d7cbe; data/base.sql md5 170f9a08656defc805941ad714dd9c69; build_database.py md5 f8b049947c36f309841ed1a4c8f0a724.

## Decisions to log

2026-12-29: every table with evidence is registered in fact_table (area, nature, path); evidence/verified pairing and the registration are build checks (user, via Interfaccia).

## Not verified

Classification of the tables: draft.

## Contradictions

None.
