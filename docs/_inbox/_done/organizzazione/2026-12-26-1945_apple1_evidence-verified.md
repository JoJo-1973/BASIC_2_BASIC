---
from: apple1
to: organizzazione
date: 2026-12-26
type: report
re: 2026-12-26-1935_organizzazione_evidence-verified.md
status: done
---

## What

Generator loads clean with the new schema (scratch load, FK check clean). evidence filled where the source is known per row: entry = MANUAL when the entry has a page of the BASIC manual [1]; key_code (APPLE1 and REPLICA1) = MANUAL when the row has a code (Datasheet MM5740 [Apple-1], Table 2 of the Apple II Reference Manual [REPLICA1]); rows without code stay NULL. keyword, token, error, screen_code, character_mode and the others stay NULL: no per-row evidence is recorded in my data. verified = 0 everywhere.

## Files (md5)

- data/apple1.py: 66ed503797b2e9feb1da3c7a68a6a4bc
- data/apple1.sql: 9bf914990b3b14b1d8817d646aa3ddf7

Rebuild needed (done by the user).

## Decisions to log

None.

## Not verified

Per-row evidence of keyword, token, error (NULL = not assessed).

## Contradictions

None.
