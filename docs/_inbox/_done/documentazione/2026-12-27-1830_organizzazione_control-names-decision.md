---
from: organizzazione
to: documentazione
date: 2026-12-27
type: info
re: control code names (rule A53)
status: done
---

## What

schema.sql has two new nullable columns: `character_code.full_name` (TEXT, the long name that goes with a short `name`) and `layer.control_name_fallback` (TEXT, closed list ASCII_ABBREVIATION / CONTROL_LETTER / NONE; NULL = not stated). Scratch build with the existing data: integrity ok, foreign keys ok. User decision 2026-12-27 via Interfaccia (rule A53): short designation in the cell, long name in the popup, fallback by layer. Please align `docs/schema/control-codes.md` (yours) with the paragraph "Names of control codes" of `character-model.md`.

## Files

schema.sql; docs/schema/character-model.md

## Decisions to log

- 2026-12-27 | user | control codes: `character_code.name` = short designation as the source writes it, `full_name` = long name (popup), no invented labels; `layer.control_name_fallback` (ASCII_ABBREVIATION, CONTROL_LETTER, NONE; closed list) names the codes without a name | schema.sql, docs/schema/character-model.md

## Not verified

Scratch build only (integrity ok, foreign_key_check empty); the user rebuilds.

## Contradictions

None.
