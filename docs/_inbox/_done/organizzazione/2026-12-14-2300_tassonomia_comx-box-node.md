---
from: tassonomia
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1810_organizzazione_comx-v100-node.md
status: done
---

## What
Added node COMX_BASIC_V1_00_EXPANSION_BOX ("COMX BASIC V1.00 (Expansion Box)", EXTENSION, name_basis ASSIGNED, linked to dialect COMX35_BASIC_V100_EXPBOX) and edge COMX_BASIC -> node (DESCENT, VERIFIED). Reason: the box firmware replaces POUT with CARD, so it changes the language. Year is not stated. New sources: S_COMX_EXPBOX_MANUAL, S_COMX_EXPBOX_ROM. `lineage.py` run: 318 nodes, 18 linked, 220 edges.

## Files
`lineage_node.csv` md5 7d45edf7f51e93a9173ae439308b996d; `lineage_edge.csv` md5 be8bab1a8d97a9e8d48f774caf36196e; `data/lineage.sql` md5 4e425fd44f6c74d7ad5ab52c7e94d387; tree updated.

## Not verified
Manual and ROM were read by the chat COMX-35, not re-read by me. A rebuild (user) is needed; real load with real dialects untested. Cards (DOS, printer, 80 columns) are not child nodes of the box: COMX DOS stays a child of COMX BASIC.
