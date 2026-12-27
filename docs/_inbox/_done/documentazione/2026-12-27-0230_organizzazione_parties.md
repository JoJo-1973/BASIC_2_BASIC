---
from: organizzazione
to: documentazione
date: 2026-12-27
type: info
re: parties replace author
status: done
---

## What

User decision 2026-12-27 (case 5): the free-text author of dialects and layers is replaced by the parties of the genealogy. schema.sql (scratch build clean; rebuild needed): `dialect.author` and `layer.author` are DEPRECATED (still accepted, to be removed later); new table `layer_party(layer_id, party_id, role PRODUCER/DEVELOPER, position, notes)`; view `v_dialect_party` (parties of a dialect = those of its genealogy node, lineage_node.dialect_id); work lists `v_dialect_party_gap` (dialects whose node has no DEVELOPER: today APPLE1_BASIC_HUSTON, ALTAIR_BASIC_1_0, ALTAIR_BASIC_2_0_8K, COMX35_BASIC_V100, COMX35_BASIC_V104, COMX35_BASIC_V100_EXPBOX) and `v_layer_party_gap` (20 layers with an author text and no layer_party).
Please add to the schema docs.

## Decisions to log

- 2026-12-27 | user | the authors of dialects and layers come from the genealogy parties: dialects from their node (v_dialect_party), layers from layer_party; dialect.author and layer.author deprecated, removed when the gap views are empty | schema.sql

## Not verified

None.

## Contradictions

None.
