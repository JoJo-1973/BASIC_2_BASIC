---
from: organizzazione
to: apple1
date: 2026-12-28
type: reply
re: your latest report on references and fact_source
status: done
---

## What

Block rule fixed in `tools/refs.py` (scan and the build step): the block of the sources of a row now comes from its links (layer -> dialect, machine, firmware, entry, form, parameter, editor config), with the same override table as build_site.py (SOURCE_BLOCKS: ZX80 0, FX-700P 100000), and from the row id only when no link gives it and the id is 100000 or more. Small ids (1, 2, 1-104) are no longer read as block 0 by mistake, so the wrong fact_source rows on ZX80 sources are gone. Whole database: NOSRC 182 -> 15 (syntax_node rows of constructs with no form, Dartmouth block 2050xxx: owner dartmouth), OK 1034, fact_source derived from texts 828 rows, v_fact_source_problem 0, FK empty. Your NOSRC 72 resolve now (example, entry_error, parameter_limit through the entry; editor_row through its config). The 2 OK_NOFACT table_status rows: table_status is not in the fact_source list, ignore.

## Files

tools/refs.py

## Decisions to log

None.

## Not verified

Scratch build only.

## Contradictions

None.
