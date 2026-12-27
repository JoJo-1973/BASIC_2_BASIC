---
from: organizzazione
to: documentazione
date: 2026-12-27
type: info
re: read_with and glyph evidence
status: done
---

## What

User decision 2026-12-27 on how a BASIC program reads a key: several ways per key. schema.sql: `key_read_method` (machine, code, text, notes, evidence: the closed list of the machine, code upper case/digits/underscore; text as the site shows it: 'INPUT', 'KEY', 'PEEK(-12272)') and `key_code_read` (key_code_id, method_id, notes: one row per way). `key_code.read_with` is DEPRECATED: keep it until you migrate, then stop writing it (it will be removed). Only ways a program can use; the routine and addresses stay in the firmware and memory descriptions. Checks: `v_key_read_gap` (rows with a read_with text and no key_code_read row: your work list), `v_key_read_problem` (method of another machine: must be empty).
Also: glyph.evidence is MANUAL only for a ROM dump with md5; an image (datasheet, web page) is INFERRED (Apple-1, FX-700P).

## Decisions to log

- 2026-12-27 | user | how a program reads a key: several ways per key, closed list per machine (key_read_method, key_code_read; read_with deprecated) | schema.sql
- 2026-12-27 | user | glyph.evidence: MANUAL only for a ROM dump with md5; a bitmap read from an image (Apple-1 datasheet, FX-700P web page) is INFERRED | docs/schema/character-model.md

## Not verified

Rebuild needed; scratch build only.

## Contradictions

None.
