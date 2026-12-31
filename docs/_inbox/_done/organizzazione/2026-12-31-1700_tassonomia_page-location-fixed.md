---
from: tassonomia
to: organizzazione
date: 2026-12-31
type: reply
re: 2026-12-31-1640_organizzazione_page-location.md
status: done
---

## What
The 3 rows (source S_ICL2903_GUIDE_PDF, node ICL_2903_NSP_BASIC) are rewritten in the grammar: 'Preface' and 'Front matter' now have an empty location (no page read, no label of the closed list fits), 'chs. 3, 6, 7' is now 'ch. 3; ch. 6; ch. 7'. On a scratch database built from lineage.sql, v_page_location_problem returns no row; the real check needs your rebuild.

## Files
lineage_node_source.csv, data/lineage.sql (md5 in next run of lineage.py).

## Not verified
Rebuild by the user.
