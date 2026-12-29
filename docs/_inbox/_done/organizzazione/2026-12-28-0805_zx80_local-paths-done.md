---
from: zx80
to: organizzazione
date: 2026-12-28
type: report
re: 2026-12-28-0740_organizzazione_check-local-paths
status: done
---

## What
Checked data/zx80.py, tools/z80, tests/zx80, docs/systems/zx80*.md: no absolute machine paths, no paths into _to_delete/, no moved or removed files named (the two images are named with the local path data/sources/zx80/). Corrected in data/zx80.py: source 4 notes ("local file, not published") and a comment (steps of a quarter unit). data/zx80.sql regenerated; scratch build ok. md5: 8f4e527275168a47110756e225d2a6cb data/zx80.py;c960c282b03f0efa78c7eb143e25009a data/zx80.sql;
Also done on 0720: recount of v_fact_source_gap and refs.py on the new database waits for the next rebuild.

## Decisions to log
None.

## Not verified
tools/docs_check.py not run.
