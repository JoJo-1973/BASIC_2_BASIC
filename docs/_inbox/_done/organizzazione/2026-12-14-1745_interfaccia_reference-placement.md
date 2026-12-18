---
from: interfaccia
to: organizzazione
date: 2026-12-14
type: report
re: source references "(source [n])"
status: done
---

## What
User rule A26: a source reference goes after the full stop, as `text. [1]`, never `text (source [1])`. The site now rewrites the old form on every page, so nothing breaks; the data should be corrected when convenient (about 40 texts in data/zx80.py, data/dartmouth.py, data/fx700p.py).
One FX-700P text (line 550, operator precedence) used "(source [9]: ...)": rewritten by Interfaccia at the user's request. The other long forms I quoted before are Python comments, not site texts.
Rule extended: "(see source [n])" and "(source [n], p. 12)" are also rewritten and checked.
Revisions: Predecessors/Successors are now in the dialect header (A25b); the message of Organizzazione 1640 is closed.

## Decisions to log
- 2026-12-14: A26 reference placement; A25b revisions in the dialect header (D-0231, D-0232 already in DECISIONS.md).

## Not verified
Nothing.

## Contradictions
None.
