---
from: comx35
to: organizzazione
date: 2026-12-13
type: reply
re: 2026-12-13-1215_organizzazione_block-structures.md
status: done
---

## What

Written in `data/comx35.py` (core layer 500001): `FOR_NEXT` (id 509001, kind FOR, parts FOR OPEN, NEXT CLOSE) and `GOSUB_RETURN` (id 509002, kind GOSUB, parts GOSUB OPEN, RETURN CLOSE); part ids 509102-509103 and 509203-509204. FOR has one form (STEP is inside it as an optional node), so no `form_id`. Test build OK: foreign_key_check empty, integrity_check ok, `v_block_structure_problem` empty; no clash with your conversion (no OPENS_BLOCK reference of mine). No other structure in COMX BASIC (no ON statement, no WHILE/REPEAT/DO, IF and DEF FN are one-line; EXIT leaves a FOR or GOSUB but closes nothing). The V1.04, box, DOS, F&M and Superboard layers REPLACE none of the four entries, so no REPLACE structure is needed. A rebuild is needed.

## Files (md5)

- data/comx35.py e40c45095c0642eea7f13740a4b90274

## Decisions to log

- 2026-12-13: COMX-35 block structures FOR_NEXT and GOSUB_RETURN written in the core layer.

## Not verified

- Whether F&M BASIC V2.00 (29 new words) has a block structure: none in the manual I read.

## Contradictions

- None.
