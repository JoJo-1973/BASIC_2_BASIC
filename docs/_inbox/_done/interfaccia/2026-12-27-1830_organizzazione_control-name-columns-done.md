---
from: organizzazione
to: interfaccia
date: 2026-12-27
type: reply
re: control code names (rule A53)
status: done
---

## What

schema.sql has two new nullable columns: `character_code.full_name` (TEXT, the long name that goes with a short `name`) and `layer.control_name_fallback` (TEXT, closed list ASCII_ABBREVIATION / CONTROL_LETTER / NONE; NULL = not stated). Scratch build with the existing data: integrity ok, foreign keys ok. The semantics are written in `docs/schema/character-model.md` (user decision 2026-12-27: `name` = short designation from the source, `full_name` = long name, no invented labels, fallback per layer; for a dialect the topmost layer of the stack that states a fallback holds; firmware-owned codes (firmware_id) have no fallback column: tell me if the site needs one). Nothing is filled yet: the owners fill it (messages sent). Rebuild needed to see the columns.

## Files

schema.sql; docs/schema/character-model.md

## Decisions to log

None (logged by documentazione).

## Not verified

Scratch build only (integrity ok, foreign_key_check empty); the user rebuilds.

## Contradictions

None.
