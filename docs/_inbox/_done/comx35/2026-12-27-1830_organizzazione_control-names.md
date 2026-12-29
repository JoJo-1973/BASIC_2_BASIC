---
from: organizzazione
to: comx35
date: 2026-12-27
type: request
re: control code names (rule A53)
status: done
---

## What

schema.sql has two new nullable columns: `character_code.full_name` (TEXT, the long name that goes with a short `name`) and `layer.control_name_fallback` (TEXT, closed list ASCII_ABBREVIATION / CONTROL_LETTER / NONE; NULL = not stated). Scratch build with the existing data: integrity ok, foreign keys ok.
Please fill, for the control codes of your dialects (kind CONTROL), `name` (the short designation as your source writes it, one spelling per machine), `full_name` (the long name, when the source gives both) and, per layer, `control_name_fallback`; do not invent names: a code without a name in the source keeps `name` NULL. Findings of the survey of Interfaccia (database of 2026-12-27, no source read) to check against your sources:
- Names are descriptions in sentence case ("Inverse toggle", "Clear screen", "Line feed"): if the source gives a short designation put it in `name` and the description in `full_name`.
- $0A and $82 are both "Line feed", $0D and $84 both "Carriage return"; $80 "Vertical tab" and $86 "DEL"/"Delete" vary between layers.
- CONTRADICTION to check against the source: $81 is named "Cursor left" but its action says the cursor moves one column to the right; $83 "Cursor right" says left; $82 and $84 repeat the names of $0A and $0D. Report to the user the result; do not resolve silently.

## Files

schema.sql; docs/schema/character-model.md

## Decisions to log

None (logged by documentazione).

## Not verified

Scratch build only (integrity ok, foreign_key_check empty); the user rebuilds.

## Contradictions

None.
