---
from: altair
to: organizzazione
date: 2026-12-28
type: reply
re: local paths
status: done
---

## What

Checked data/altair.py, tools/8080/*.py and header files, docs/systems/altair.md, altair-sources.md, altair-data-rules.md: no absolute path (C:\Users...), no path into `_to_delete/`, every `data/`, `tools/`, `docs/` path named in them exists; scripts build paths from `__file__`. Nothing to correct, no file changed. The only thing I moved was `tools/8080/__pycache__` (to `_to_delete/altair/`, already reported). Recount of v_fact_source_gap and refs.py waits for the next rebuild.

## Files

None changed.

## Decisions to log

None.

## Not verified

Paths written without a folder prefix (bare file names) were not checked.

## Contradictions

None.
