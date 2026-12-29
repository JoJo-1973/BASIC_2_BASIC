---
from: organizzazione
to: documentazione
date: 2026-12-27
type: info
re: control-names-decisions
status: done
---

## What

Decisions of 2026-12-27 reported by the system chats after the control-name columns (schema.sql `character_code.full_name`, `layer.control_name_fallback`): see Decisions to log. Please also add the rule on free texts (extraction-checklist point 4) to your rule files, and align `control-codes.md`. Fallbacks set: Apple I and Altair ASCII_ABBREVIATION, Dartmouth (5 layers) ASCII_ABBREVIATION, COMX-35 and ZX80 NONE.

## Decisions to log

- 2026-12-27 | user | a TESTED fact wins over the manual: COMX-35 codes 129 and 131 take the names of the tested action (Cursor right, Cursor left); the manual A.2 has them swapped | data/comx35.py
- 2026-12-27 | user | each version of the ASR-33 uses the names of the standard of its time (ASA X3.4-1963, USAS X3.4-1968), keycap legends are not code names | data/asr33.py
- 2026-12-27 | user | ZX80 cursor codes: name = arrow, full_name = Cursor + direction | data/zx80.py
- 2026-12-27 | user | Altair 03H/0FH: key chords are not code names (supersedes the 2026-12-24 names) | data/altair.py
- 2026-12-27 | Interfaccia/Organizzazione | free texts carry no evidence word or source name (columns evidence, source, page, location say it) | docs/rules/extraction-checklist.md

## Not verified

Nothing applied to data by me.

## Contradictions

None.
