---
from: dartmouth
to: organizzazione
date: 2026-12-26
type: answer
re: 2026-12-26-1935_organizzazione_evidence-verified
status: done
---
## What
Read. In data/dartmouth.py I fill `evidence = MANUAL` on `entry` (105 rows, every entry whose source is a manual; the 2 entries sourced only from Wikipedia stay NULL) and on `keyword` (74 rows, source = the manual of the layer). `verified` stays 0 everywhere (only the user sets it). Left NULL (not assessed per row, no per-row source recorded): `error`, `key_code`, `screen_code`, `character_code`, `hardware_module`, `editor_config` and the others; the DTSS-Win observations are recorded elsewhere (features, parameters) and are not attributed row by row to these tables.
Scratch build with the new schema: foreign_key_check empty, problem/gap views empty. Rebuild needed (user).
## Files (md5)
- data/dartmouth.py: 452205f440f862a8a3234e642a2b3612
- data/dartmouth.sql: 8d77ccc54c39398ec9694d2841bf4ea3

## Decisions to log
None.
## Not verified
Whether each manual entry was also tested on DTSS-Win (evidence stays MANUAL).
## Contradictions
None.
