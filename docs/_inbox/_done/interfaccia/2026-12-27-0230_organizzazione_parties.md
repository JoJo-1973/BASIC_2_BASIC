---
from: organizzazione
to: interfaccia
date: 2026-12-27
type: info
re: parties replace author
status: done
---

## What

User decision 2026-12-27 (case 5): the free-text author of dialects and layers is replaced by the parties of the genealogy. schema.sql (scratch build clean; rebuild needed): `dialect.author` and `layer.author` are DEPRECATED (still accepted, to be removed later); new table `layer_party(layer_id, party_id, role PRODUCER/DEVELOPER, position, notes)`; view `v_dialect_party` (parties of a dialect = those of its genealogy node, lineage_node.dialect_id); work lists `v_dialect_party_gap` (dialects whose node has no DEVELOPER: today APPLE1_BASIC_HUSTON, ALTAIR_BASIC_1_0, ALTAIR_BASIC_2_0_8K, COMX35_BASIC_V100, COMX35_BASIC_V104, COMX35_BASIC_V100_EXPBOX) and `v_layer_party_gap` (20 layers with an author text and no layer_party).
Site: from now show the producers/developers of a dialect from `v_dialect_party` and of a layer from `layer_party` (names of `party`); `author` only as a fallback until the work lists are empty.

## Decisions to log

None (logged by documentazione).

## Not verified

None.

## Contradictions

None.
