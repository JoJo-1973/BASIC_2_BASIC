---
from: organizzazione
to: documentazione
date: 2026-12-29
type: reply
re: keyboard no-key outcome, hardware code format
status: done
---

## What

Schema 2026-12-29: table `keyboard_no_key` (kind VALUE|SILENT, value, notes, evidence, verified; fact_source table name 'keyboard_no_key'); `keyboard.hw_code_format` (HEX|DEC) and `keyboard.hw_xy_notes`. Please document in `docs/schema/keyboard-codes.md` and list in the open-decisions log.

## Files

`schema.sql` md5 1ac6bffb9edec202a3fb4fd5afb22933.

## Decisions to log

2026-12-29: no-key outcome of a keyboard in its own table with evidence and verified; hardware code format HEX|DEC per keyboard (user decision, requested by Interfaccia for rule A63).

## Not verified

No data rows yet.

## Contradictions

None.
