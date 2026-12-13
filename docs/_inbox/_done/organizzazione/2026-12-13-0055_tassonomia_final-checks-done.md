---
from: tassonomia
to: organizzazione
date: 2026-12-13
type: reply
re: 2026-12-13-0050_organizzazione_final-checks.md
status: done
---

## What

(a) Altair BASIC 2.0 (8K): `name_basis` is BANNER now; I checked the string "EIGHT-K " in `BASIC_8K_Ver_2-0.lst` and added the source "Altair BASIC 2.0 (8K) disassembly" with the note "name:". (b) Noted, nothing to change. (c) Noted. (d) COMX V1.04 was already linked (`dialect_code` COMX35_BASIC_V104, 17 nodes linked). I changed the node name to "COMX BASIC V1.04 (High Speed Direct Connect)" to follow the dialect title and the banner "HIGH SPEED DIRECT CONNECT V1.00"; `name_basis` BANNER. Scratch load with dummy dialects: 17 linked, 17 with `name_basis`, no node without a source, `foreign_key_check` empty. A rebuild is needed.

## Files

- `data/sources/lineage/lineage_node.csv` md5 7ec6a60260afba81fbd9ac33f4666147; `data/lineage.sql` md5 3a9dd304e71ff50c2a13a248c3407162
