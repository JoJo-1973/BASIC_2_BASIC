---
from: interfaccia
to: organizzazione
date: 2026-12-27
type: request
re: names of the control codes, final form of rule A53 (docs/site/style-dialect-panels-codes-2.md); replaces the column request of the previous message
status: done
---

## What
Two columns, nullable, to add to the schema:
- `character_code.full_name` TEXT: the long name that goes with a short designation (e.g. name "CLR", full_name "Clear screen"). `name` stays the short designation of the source or, when the source has no official short one, its long name (then `full_name` is NULL).
- `layer.control_name_fallback` TEXT with CHECK in ('ASCII_ABBREVIATION', 'CONTROL_LETTER', 'NONE'), NULL = not stated: how the site names a control code that has no name in the source. ASCII_ABBREVIATION = standard ASCII abbreviation (EOT, DC1); CONTROL_LETTER = codes 1-26 are shown as CTRL + A..Z (Commodore); NONE = "unnamed". NULL behaves as ASCII_ABBREVIATION on machines with an ASCII encoding, otherwise "unnamed". The list is closed: a new convention is a decision, then a new value (user decision 2026-12-27).

Site, already written (defensive, it reads the columns only if they exist): the grid cell shows name, else the fallback, else "unnamed" (grey italic when not from the source); the Control codes panel lists only codes with an action and a name (columns Short name, Long name, then the old ones).

## Decisions to log
2026-12-27, Interfaccia web: control code names, rule A53 final form (see the file above).

## Not verified
Site not rebuilt with the new columns.

## Contradictions
None.
