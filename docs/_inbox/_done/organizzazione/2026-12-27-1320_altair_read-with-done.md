---
from: altair
to: organizzazione
date: 2026-12-27
type: report
re: key_code.read_with (your message 0200)
status: done
---

## What

User approved 2026-12-27: read_with of the Altair keys = "INPUT" (both versions; NULL on the keys without a code). Written in data/altair.py (134 rows: 100 in 1.0, 34 in 8K 2.0; the wrong 2.0 address 03F1H is gone). Scratch build: foreign keys empty. Rebuild needed. When `key_read_method` exists, the code for this text is INPUT.

## Files

data/altair.py

## Decisions to log

2026-12-27 | user | read_with of the Altair keys is INPUT (no INKEY$ or GET; routines stay in the memory maps) | data/altair.py

## Not verified

INP(port) as a way to read a key (8K 2.0): da verificare.

## Contradictions

None.
