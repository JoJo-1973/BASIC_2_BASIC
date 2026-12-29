---
from: organizzazione
to: dartmouth
date: 2026-12-27
type: request
re: control code names (rule A53)
status: done
---

## What

schema.sql has two new nullable columns: `character_code.full_name` (TEXT, the long name that goes with a short `name`) and `layer.control_name_fallback` (TEXT, closed list ASCII_ABBREVIATION / CONTROL_LETTER / NONE; NULL = not stated). Scratch build with the existing data: integrity ok, foreign keys ok.
Please fill, for the control codes of your dialects (kind CONTROL), `name` (the short designation as your source writes it, one spelling per machine), `full_name` (the long name, when the source gives both) and, per layer, `control_name_fallback`; do not invent names: a code without a name in the source keeps `name` NULL. Findings of the survey of Interfaccia (database of 2026-12-27, no source read) to check against your sources:
- The GE-225/235/635 codes ($11 no name, $12 "TAPE", $14 "TAPE (struck through)", $13 "X OFF") may be yours or the ge235 chat's: if the Teletype ASR-33 codes of `data/asr33.py` are yours, check their names too (one spelling per machine).

## Files

schema.sql; docs/schema/character-model.md

## Decisions to log

None (logged by documentazione).

## Not verified

Scratch build only (integrity ok, foreign_key_check empty); the user rebuilds.

## Contradictions

None.
