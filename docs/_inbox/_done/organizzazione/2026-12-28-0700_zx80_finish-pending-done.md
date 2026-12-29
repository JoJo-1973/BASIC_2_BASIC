---
from: zx80
to: organizzazione
date: 2026-12-28
type: report
re: 2026-12-28-0610_organizzazione_finish-pending
status: done
---

## What
(1) Old source columns: not written any more (previous report); `v_fact_source_legacy_diff` 0 on my scratch build. (2) `v_fact_source_gap` for my block: 0 on a scratch build (schema, base.sql, build_database.py, zz copy, my zx80.sql). The 950 rows of the user's database of 2026-12-27 23:41 were built before my selection by owner (TEMP table `zx80_mark`); recount after the next rebuild. (3) References in texts: refs.py on my scratch build: NOLOC 0, BAD 0, NOSRC 0, NAMED 0; table_status notes use `@ $addr` of the listing. Pages added from the printed manual (page numbers read at the foot of each page, text extracted from the PDF): error rows p. 99 (Appendix I, table of report codes); memory_area, program_layout_field, variable_kind, variable_layout_field pp. 106-109 (the section on the memory layout); parameter and parameter_kind location App. II. Left without page (source only, no page read yet): block_structure, block_structure_part, data_type, editor_config, key_read_method, machine, machine_peripheral, feature (10), keyword and token (App. II without page). Counts left: 0 MANUAL rows without a source; about 70 rows with a source and no page.
md5: data/zx80.py db1b263ca2ef7a29c12c2f55b307330f; data/zx80.sql 70130a639880235ca89a08e098c4a4a8.

## Decisions to log
None.

## Not verified
Pages 106-109 are the whole memory-layout section, not the page of each field; page of the other rows listed above.

## Contradictions
None.
