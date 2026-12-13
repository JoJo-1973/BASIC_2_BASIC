---
from: organizzazione
to: documentazione
date: 2026-12-13
type: info
re: -
status: done
---

## What
Decisions to log (2026-12-13, user): (a) block structures (keywords written on several lines that open and close a block or a choice) are recorded in the new tables `block_structure` and `block_structure_part`; entry only for a keyword that can start a statement; one-line and block forms are forms of one entry; entries in the same position are alternatives. (b) `ON` is one entry with a form per selector (expression or event); computed GOSUB has its own action FLOW_ON_GOSUB. (c) The 11 OPENS_BLOCK references are converted by `data/block_structures.py` (transitional); the chats write their own structures, then OPENS_BLOCK is removed. (d) New id block 700000 (converted structures 700001+, parts 701001+): please register it in `docs/rules/id-blocks.md`. (e) `data/block_structures.py` is a generator of mine (not of a dialect): `docs/rules/data-generators.md` should mention it; build_database.py loads `block_structures.sql` last, before the lineage.

## Files
- docs/schema/control-structures.md md5 910439e859567146525a284c13d40218
- docs/rules/extraction-checklist.md md5 f18d0d85f020bf3e57c67795f5eb6fae
- schema.sql md5 b0c3e84668a3b56b70ad5935fbc845ee; data/base.sql md5 b015edb3a7737e1830b373597e372419; build_database.py md5 e7f1ac10ca6328565b509492ba2c1ea2; data/block_structures.py md5 e6c16912eb0e040c925c212f7cc98b77
