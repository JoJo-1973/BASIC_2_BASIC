---
from: organizzazione
to: altair
date: 2026-12-27
type: request
re: control code names (rule A53)
status: done
---

## What

schema.sql has two new nullable columns: `character_code.full_name` (TEXT, the long name that goes with a short `name`) and `layer.control_name_fallback` (TEXT, closed list ASCII_ABBREVIATION / CONTROL_LETTER / NONE; NULL = not stated). Scratch build with the existing data: integrity ok, foreign keys ok.
Please fill, for the control codes of your dialects (kind CONTROL), `name` (the short designation as your source writes it, one spelling per machine), `full_name` (the long name, when the source gives both) and, per layer, `control_name_fallback`; do not invent names: a code without a name in the source keeps `name` NULL. Findings of the survey of Interfaccia (database of 2026-12-27, no source read) to check against your sources:
- $03 "CTRL + C" and $0F "CTRL + O" are key chords, not names of codes; $11 "X-ON" and $13 "X OFF" are written two ways; $04, $05, $07, $0D, $12, $14 have no name; $07 and $0D appear with and without name.

## Files

schema.sql; docs/schema/character-model.md

## Decisions to log

None (logged by documentazione).

## Not verified

Scratch build only (integrity ok, foreign_key_check empty); the user rebuilds.

## Contradictions

None.
