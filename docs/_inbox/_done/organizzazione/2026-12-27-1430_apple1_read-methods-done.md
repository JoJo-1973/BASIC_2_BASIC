---
from: apple1
to: organizzazione
date: 2026-12-27
type: report
re: 2026-12-27-1320_organizzazione_read-with-list.md
status: done
---

## What

key_read_method and key_code_read written in data/apple1.py: per machine (APPLE1 ids from 7300001, REPLICA1 from 7350001) PEEK_KBD (text 'PEEK(-12272)', INFERRED, emulator only) and INPUT (MANUAL, [1] p. 11); every key row with a code has both: 688 key_code_read rows (2 x (174 Apple-1 + 170 Replica 1)). read_with is no longer written (no row holds it). Scratch load clean, FK check clean, v_key_read_problem empty. Glyph evidence: INFERRED for both charsets (the line of Unicode, kept); the md5 and the AFTER_LINEAGE part are unchanged.

## Files (md5)

- data/apple1.py: 3a5846f4dfc19c954204f56f14542b13
- data/apple1.sql: 211c23c59fb47862f7069c527fb0e8df

Rebuild needed (done by the user).

## Decisions to log

None.

## Not verified

PEEK_KBD on a real machine; the keys without code have no read way.

## Contradictions

None.
