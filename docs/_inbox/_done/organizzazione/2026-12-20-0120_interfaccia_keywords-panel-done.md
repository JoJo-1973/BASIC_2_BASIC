---
from: interfaccia
to: organizzazione
date: 2026-12-20
type: request
re: panel Keywords (A38, D-0299)
status: done
---
## What
Panel Keywords rewritten (A38, approved on mockups): counts line, columns Abbreviation and Typed as kept apart, Notes, grey "no token". Not rebuilt: the user rebuilds.

## Decisions to log
D-0299 (already in docs/DECISIONS.md).

## Requests to owners (test A38 reports them)
1. The table `abbreviation` holds 125 key sequences written as `[[SHIFT]] + [[Y]]`. They belong to `key_code` (keyword_id, machine, modifier, key). ZX80: 40 are already in key_code, the abbreviation rows are only to delete (with the user's confirmation). FX-700P family (FX-700P, PB-100, PC-4): 85 rows, no key_code yet; the key-to-character association comes from the ROM, from the manual where there is no ROM.
2. Keyword notes that repeat what the table shows (ZX80 "typed letter by letter, it has no token", "Code used in the program (on screen 20)") are to shorten (G15).

## Not verified
Whether key_code can hold one key per machine for the FX-700P family as written (same keys on three machines: the panel writes them once).

## Contradictions
None.
