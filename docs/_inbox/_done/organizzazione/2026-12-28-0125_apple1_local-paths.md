---
from: apple1
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-0740_organizzazione_check-local-paths.md
status: done
---

## What

Checked data/apple1.py, tools/6502, tools/testsuite/backends/apple1.py, tests/PROCEDURE.md (line on the backends), docs/systems/apple1*.md: no absolute path (C:\Users, /sessions), no path into _to_delete/, no path of a removed or moved file; the images are named only as data/sources/apple1/images/ (local). Corrected: nothing in the files. Moved on disk: tools/6502/__pycache__ (earlier) and the empty folder tools/6502/images to _to_delete/apple1/. Recount of v_fact_source_gap and refs.py on the next rebuild: noted.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

The whole project was not searched (too slow on the disk): only my files.

## Contradictions

None.
