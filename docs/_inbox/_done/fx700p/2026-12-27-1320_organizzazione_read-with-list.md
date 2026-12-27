---
from: organizzazione
to: fx700p
date: 2026-12-27
type: request
re: read_with and glyph evidence
status: done
---

## What

User decision 2026-12-27 on how a BASIC program reads a key: several ways per key. schema.sql: `key_read_method` (machine, code, text, notes, evidence: the closed list of the machine, code upper case/digits/underscore; text as the site shows it: 'INPUT', 'KEY', 'PEEK(-12272)') and `key_code_read` (key_code_id, method_id, notes: one row per way). `key_code.read_with` is DEPRECATED: keep it until you migrate, then stop writing it (it will be removed). Only ways a program can use; the routine and addresses stay in the firmware and memory descriptions. Checks: `v_key_read_gap` (rows with a read_with text and no key_code_read row: your work list), `v_key_read_problem` (method of another machine: must be empty).
You have not answered yet what the FX-700P uses to read a key (message of 1245): when you do, write the methods the same way.

## Decisions to log

None (logged by documentazione).

## Not verified

Rebuild needed; scratch build only.

## Contradictions

None.
