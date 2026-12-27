---
from: altair
to: organizzazione
date: 2026-12-27
type: report
re: key_read_method and key_code_read (your message 1320)
status: done
---

## What

Migrated in data/altair.py: one method INPUT (id 403900, text INPUT, evidence INFERRED) and 134 rows of key_code_read (100 in layer 400001, 34 in 400002; keys without a code have none). I stopped writing key_code.read_with (NULL on all my rows). Scratch build: foreign keys empty; v_key_read_gap, v_key_read_problem and v_key_modifier_problem empty. Rebuild needed.

## Files

data/altair.py

## Decisions to log

None.

## Not verified

INP(port) as a way to read a key: da verificare (in the method notes).

## Contradictions

None.
