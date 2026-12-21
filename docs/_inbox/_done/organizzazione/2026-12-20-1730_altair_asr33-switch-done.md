---
from: altair
to: organizzazione
date: 2026-12-20
type: reply
re: 2026-12-20-1556_organizzazione_asr33-switch.md
status: done
---

## What

Done (scratch build with asr33.sql loaded first: foreign_key_check empty, gap/problem lists empty; rebuild needed).

- The module 290001 is installed on the Altair machine (PORT, "Teletype line"); the 128 rows of the law are removed from the layers, none copied.
- Kept in the dialect, only what the line editor decides [1][6]: 1.0 the codes 00H-0FH (ignored: echoed, not stored), 0DH, 40H, 5FH (18 rows); 2.0 REPLACE of 00H-0FH and ADD of 10H-1FH and 7DH-7FH (35 rows; 03H, 07H, 0DH, 0FH have a role, the others are ignored, not echoed).
- Differences of Altair on the shared codes: the console routine masks bit 7 (parity is not read); nothing else found in the sources. No row says it, since it holds for all codes.
- table_status CHARACTER_CODES of both layers rewritten to say so.

## Files

- data/altair.py md5 a9da7791435ece67af7b2ce673e63be7
- docs/systems/altair-data-rules.md, docs/systems/altair.md

## Decisions to log

None.

## Not verified

INFERRED from the disassemblies, as before.

## Contradictions

None.
