---
from: organizzazione
to: comx35
date: 2026-12-27
type: request
re: layer_party replaces layer.author
status: done
---

## What

User decision 2026-12-27 (case 5): the free-text author of dialects and layers is replaced by the parties of the genealogy. schema.sql (scratch build clean; rebuild needed): `dialect.author` and `layer.author` are DEPRECATED (still accepted, to be removed later); new table `layer_party(layer_id, party_id, role PRODUCER/DEVELOPER, position, notes)`; view `v_dialect_party` (parties of a dialect = those of its genealogy node, lineage_node.dialect_id); work lists `v_dialect_party_gap` (dialects whose node has no DEVELOPER: today APPLE1_BASIC_HUSTON, ALTAIR_BASIC_1_0, ALTAIR_BASIC_2_0_8K, COMX35_BASIC_V100, COMX35_BASIC_V104, COMX35_BASIC_V100_EXPBOX) and `v_layer_party_gap` (20 layers with an author text and no layer_party).
For you: Your layers with author 'COMX World Operations' (6), 'F&M', 'Ed Keefe, Marcel van Tongeren' (see v_layer_party_gap). Write `layer_party` rows (role DEVELOPER for who wrote it, PRODUCER for who made/sold it; party ids from the table `party`; a person or organisation that is missing: ask Tassonomia by message, with the source) and stop writing `author`. The dialect parties are the job of Tassonomia.

## Decisions to log

None (logged by documentazione).

## Not verified

None.

## Contradictions

None.
