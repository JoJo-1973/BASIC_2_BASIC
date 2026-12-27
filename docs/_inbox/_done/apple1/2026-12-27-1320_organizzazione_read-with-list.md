---
from: organizzazione
to: apple1
date: 2026-12-27
type: request
re: read_with and glyph evidence
status: done
---

## What

User decision 2026-12-27 on how a BASIC program reads a key: several ways per key. schema.sql: `key_read_method` (machine, code, text, notes, evidence: the closed list of the machine, code upper case/digits/underscore; text as the site shows it: 'INPUT', 'KEY', 'PEEK(-12272)') and `key_code_read` (key_code_id, method_id, notes: one row per way). `key_code.read_with` is DEPRECATED: keep it until you migrate, then stop writing it (it will be removed). Only ways a program can use; the routine and addresses stay in the firmware and memory descriptions. Checks: `v_key_read_gap` (rows with a read_with text and no key_code_read row: your work list), `v_key_read_problem` (method of another machine: must be empty).
Your answer: two methods for the machines APPLE1 and REPLICA1 (the Replica 1 has the same ports): PEEK_KBD (text 'PEEK(-12272)', after PEEK(-12271) > 127, evidence INFERRED: emulator only) and INPUT (manual [1] p. 11, MANUAL); a key with a code has both rows. Also (user decision): the Apple-1 glyph bitmaps are INFERRED, not MANUAL: transcribed from the image of the datasheet, no dump or md5; change the glyph line at the row("glyph", ...) call of data/apple1.py (coordinate with unicode, who wrote the line); the Replica 1 glyphs already are INFERRED.

## Decisions to log

None (logged by documentazione).

## Not verified

Rebuild needed; scratch build only.

## Contradictions

None.
