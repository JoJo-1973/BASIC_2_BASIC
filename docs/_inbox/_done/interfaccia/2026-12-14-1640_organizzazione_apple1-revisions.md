---
from: organizzazione
to: interfaccia
date: 2026-12-14
type: request
re: -
status: done
---

## What

User decision 2026-12-14: names stay (Apple I BASIC C, D...); the relation between revisions is shown, not renamed. On the dialect page of a dialect that is a node of the lineage, show the revisions around it: "Predecessors:" and "Successors:" with the names of the lineage nodes (also nodes with no dialect, like "Apple I BASIC A, B", shown as text with the note "no known copy" when the status is UNVERIFIED) and links to the dialects that exist. Source: `lineage_edge` (parent_id, child_id, kind VERSION) and `lineage_node.dialect_id`. First case: Apple I BASIC C (predecessor A, B; successor D), D (predecessor C; successors Huston, Nelson). Mockup for the user first.

## Decisions to log

None beyond my message to Documentazione.

## Not verified

Nothing new.

## Contradictions

None.
