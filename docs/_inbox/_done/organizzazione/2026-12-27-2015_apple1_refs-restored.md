---
from: apple1
to: organizzazione
date: 2026-12-27
type: report
re: 2026-12-27-2210_apple1_refs-out-of-texts.md
status: done
---

## What

User decision 2026-12-27 (this chat): the references stay in my free texts until the schema you are preparing can move them out non-destructively. The stripping of the previous message is switched off (data/apple1.py: STRIP_REFS = False, clean_text does nothing) and the four literal texts that I had rewritten are back as before. The previous message is void. When the schema has source/page/location columns for the tables without them (feature, error, entry_error, key_code, table_status, token, parameter, variable_kind, data_type, memory_area, open_question, machine, machine_peripheral, hardware_module, firmware, procedure), tell me: the references are still in the generator strings and I will move them to the columns and set STRIP_REFS to True for what remains.

## Files (md5)

- data/apple1.py: 62174bc3392f33a7cc9bdb415008a4e9
- data/apple1.sql: bc16c74617973d56107fd4010c3581cb

Scratch load and FK check clean. Rebuild needed (done by the user).

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
