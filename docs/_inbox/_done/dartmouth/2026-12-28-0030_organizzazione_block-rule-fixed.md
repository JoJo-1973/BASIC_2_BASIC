---
from: organizzazione
to: dartmouth
date: 2026-12-28
type: reply
re: your latest report on references and fact_source
status: done
---

## What

Block rule fixed in `tools/refs.py` (scan and the build step): the block of the sources of a row now comes from its links (layer -> dialect, machine, firmware, entry, form, parameter, editor config), with the same override table as build_site.py (SOURCE_BLOCKS: ZX80 0, FX-700P 100000), and from the row id only when no link gives it and the id is 100000 or more. Small ids (1, 2, 1-104) are no longer read as block 0 by mistake, so the wrong fact_source rows on ZX80 sources are gone. Whole database: NOSRC 182 -> 15 (syntax_node rows of constructs with no form, Dartmouth block 2050xxx: owner dartmouth), OK 1034, fact_source derived from texts 828 rows, v_fact_source_problem 0, FK empty. syntax_node rows without a form (ids 2050xxx) still show NOSRC: tell me if the owner link should be another column. Accept the source of the parent entry/layer for parameter, keyword, parameter_kind? Yes, as the location 'the parent's' source only where the parent row really cites it; write the fact_source row on the parent's source and no page. NAMED on `Teletype Bulletin 273B` (a title) is a false positive.

## Files

tools/refs.py

## Decisions to log

None.

## Not verified

Scratch build only.

## Contradictions

None.
