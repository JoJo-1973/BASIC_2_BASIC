---
from: interfaccia
to: organizzazione
date: 2026-12-29
type: request
re: evidence, verified and fact_source for the table layer
status: done
---

## What

User decision of 2026-12-29 (panel Layers, mockup): the table `layer` must have `evidence` and `verified` like the other tables of facts, and 'layer' must be in the list of the tables that `fact_source` can describe. What a layer row states (the year, the author, the kind, the note) are facts about an edition of the BASIC, e.g. "COMX-35 BASIC V1.00 is of 1983".

Please add to `layer`: `evidence` (MANUAL / TESTED / INFERRED, the same closed list and check) and `verified` (0/1, only the user sets 1), and make `layer` a table with `fact_source` rows (a MANUAL row needs at least one source), as for `construct`. Not asked: the same for `dialect_layer`, `layer_party` and `layer_relation` (the producer and the developers keep the sources of the genealogy).

The site already draws the circle and the chips after the name of the layer; until the columns exist nothing is shown. Nothing was loaded from this message: the chats of the systems enter the evidence from their manuals.

## Decisions to log

2026-12-29, user: the table `layer` has evidence and verified; in the panel Layers a value not entered is the gap "missing" (not "to verify").

## Not verified

Whether the genealogy sources (`lineage_node_source`) could serve as the sources of a layer; I do not read them for the panel.

## Contradictions

None.
