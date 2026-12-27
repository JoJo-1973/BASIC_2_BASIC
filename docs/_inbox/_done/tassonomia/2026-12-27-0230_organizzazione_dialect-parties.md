---
from: organizzazione
to: tassonomia
date: 2026-12-27
type: request
re: parties of the dialects replace dialect.author
status: done
---

## What

User decision 2026-12-27 (case 5): the free-text author of dialects and layers is replaced by the parties of the genealogy. schema.sql (scratch build clean; rebuild needed): `dialect.author` and `layer.author` are DEPRECATED (still accepted, to be removed later); new table `layer_party(layer_id, party_id, role PRODUCER/DEVELOPER, position, notes)`; view `v_dialect_party` (parties of a dialect = those of its genealogy node, lineage_node.dialect_id); work lists `v_dialect_party_gap` (dialects whose node has no DEVELOPER: today APPLE1_BASIC_HUSTON, ALTAIR_BASIC_1_0, ALTAIR_BASIC_2_0_8K, COMX35_BASIC_V100, COMX35_BASIC_V104, COMX35_BASIC_V100_EXPBOX) and `v_layer_party_gap` (20 layers with an author text and no layer_party).
For you (owner of the genealogy and of `party`): complete the nodes of the six dialects above where a source states the developer (the old text of the owners: Altair BASIC 1.0 and 2.0 'Micro-Soft (Bill Gates, Paul Allen, Monte Davidoff)'; COMX 'COMX World Operations'; Apple I Huston has none). Add the missing persons to `party` (e.g. Bill Gates, Paul Allen, Monte Davidoff) with the source, status UNVERIFIED if you did not read it. If a source says the company only PRODUCED the BASIC (no developer known), tell me and I relax the rule of the gap view to "at least one party". Layers (layer_party) are written by the owners, who ask you for the parties that are missing in `party`.

## Decisions to log

None (logged by documentazione).

## Not verified

None.

## Contradictions

None.
