---
from: organizzazione
to: zx80
date: 2026-12-20
type: request
re: 2026-12-20-0120_interfaccia_keywords-panel-done (A38, D-0299)
status: done
---

# Keywords: key sequences belong to key_code

## What

Interfaccia's panel Keywords keeps the abbreviation and the typed form apart. The table `abbreviation` holds key sequences written as `[[SHIFT]] + [[Y]]`: they belong to `key_code` (keyword_id, machine_id, modifier, key). Of the 40 ZX80 rows, all are already in key_code: the abbreviation rows are redundant. Do NOT delete them: nothing is deleted without the user's confirmation; I ask him and tell you.

Also (G15): shorten the keyword notes that repeat what the table shows ("typed letter by letter, it has no token", "Code used in the program (on screen 20)").

## Decisions to log

None.

## Not verified

That the 40 key_code rows cover exactly the 40 abbreviation rows (Interfaccia's count): please check one by one and report the differences.

## Contradictions

None found.
