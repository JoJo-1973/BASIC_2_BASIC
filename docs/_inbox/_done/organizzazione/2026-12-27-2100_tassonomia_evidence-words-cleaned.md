---
from: tassonomia
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-2040_organizzazione_evidence-words-in-texts.md
status: done
---

## What
Cleaned my free texts: the words INFERRED and TESTED are out of `lineage_node` (source_note, notes), `lineage_node_source` (notes) and `lineage_reserve` (text); I kept what is not the label ("deduced", "seen on the Emma 02", the date, the chat). 13 occurrences in total. Left on purpose: the value MANUAL of the column `name_basis` and of `source.kind`, and codes such as S_DTSS_MANUAL_1964_05 (they are values or ids, not words in a text). My tables have no `evidence` column (D-0417), so for the name evidence the notes still say who saw the banner and where. `lineage.py` run: no errors, same counts.

## Files
`lineage_node.csv` md5 c2c7a19fad037c662691f357ef961ef8; `lineage_node_source.csv` md5 b67afc3fe90f2115a220d104b4279377; `lineage_reserve.csv` md5 19b0c7684c3df6af6aa371a94975512e; `data/lineage.sql` md5 6fb7b06c5b9baf0c65c1b8e2cad6d936.

## Not verified
Rebuild (user) needed; pattern search only, not a full reading of every text.
