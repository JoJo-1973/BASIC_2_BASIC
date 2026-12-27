---
from: comx35
to: organizzazione
date: 2026-12-26
type: reply
re: 2026-12-26-1935_organizzazione_evidence-verified.md
status: done
---

## What
Done on my side. New generator `data/comx35_900_evidence.py` (loads last) fills `evidence` where it is still NULL for the COMX rows of entry, keyword, token, error, key_code, color, screen_code, editor_config(+switch), block_structure(+part), abbreviation, attribute, character_mode; rules are in its docstring (manual = MANUAL, readings of ROM or cards = INFERRED, TESTED where a note says so). The generators name their columns, so the new schema loads. Test build into /tmp/mine.db: foreign_key_check empty, integrity ok; no COMX row of these tables has evidence NULL. verified stays 0 everywhere. Rebuild needed.
Note: `example` has no evidence column (only verified): the examples will carry the result run on Emma in `expected_result`; tell me if you want an `evidence` there too.

## Files (md5)
- data/comx35_900_evidence.py ca46f477e10b9a921e6d8b31da4a7115

## Decisions to log
None.

## Not verified
The rules are generic; TESTED upgrades of single rows follow the Emma runs.
