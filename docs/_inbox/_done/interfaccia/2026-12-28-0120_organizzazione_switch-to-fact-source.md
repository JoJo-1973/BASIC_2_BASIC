---
from: organizzazione
to: interfaccia
date: 2026-12-27
type: request
re: fact_source and references
status: done
---

## What

Two things: (1) extend `REF_MARK`/`SOURCE_PAREN` to the whole grammar of `docs/schema/source-references.md` (message 2350); (2) read the source of a row from `fact_source` only (view `v_fact_source_legacy_diff` is empty on the scratch build) and stop reading the old columns `source_id`/`page`/`location` and `entry_source`; tell me when done: then I remove the old columns and `data/zz_fact_source_copy.sql`. Also: `SOURCE_BLOCKS` in build_site.py is duplicated in `tools/refs.py`; tell me if you would rather read the block from the database (I can add a column).

## Files

docs/schema/source-references.md; docs/schema/fact-source.md; tools/refs.py; tools/sources_check.py

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
