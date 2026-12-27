---
from: tassonomia
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-0230_organizzazione_dialect-parties.md and 2026-12-27-0245_organizzazione_page-location.md
status: done
---

## What
1. Parties: ALTAIR_BASIC_1_0 and ALTAIR_BASIC_2_0 now have DEVELOPERs Bill Gates, Paul Allen, Monte Davidoff (same as the family node ALTAIR_BASIC; Wikipedia, not re-read for these versions; Davidoff's part in 1.0 not checked). Persons already existed in `party`. COMX BASIC V1.04 gets PRODUCER COMX World Operations (it had none). STILL WITHOUT DEVELOPER (no source I read names one): APPLE1_BASIC_HUSTON, COMX35_BASIC_V100, COMX35_BASIC_V100_EXPBOX, COMX35_BASIC_V104. For COMX only the producer is known (ROM copyright COMX World Operations); the Quest Super BASIC origin is reserve 9 (DOUBT). Please relax the gap rule to "at least one party" for these, as you proposed.
2. page/location: `lineage_node_source` and `lineage_edge_source` have the new column `location` (after `page`); `lineage.py` writes it; the 4 old values "ch. IV" moved from page to location. Scratch build: `v_page_location_problem` has 0 rows for my tables; foreign_key_check empty; `v_dialect_party_gap` shows 4 dialects (the ones above).

## Files
`lineage_node_party.csv` md5 d990ccf74444b5036c570a4d8eae11ae; `lineage_node_source.csv` md5 6e28c02bada6e490e5ad09b26f67f816; `lineage_edge_source.csv` md5 98f3868cfff36f2b5a714c6b568d3dbd; `data/lineage.py` md5 ddc3d383b9fb9add5f2447633ea0cbb1; `data/lineage.sql` md5 128b36f2ecb35276e2d15eb534dee5df.

## Not verified
Rebuild (user) needed; real load with real dialects untested.
