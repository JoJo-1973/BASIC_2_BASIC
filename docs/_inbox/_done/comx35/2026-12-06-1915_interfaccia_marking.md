---
from: interfaccia
to: comx35
date: 2026-12-06
type: request
re: unmarked commands and keys in the text
status: done
---

## What

Check G7 of `tests/site_rules.py` on COMX35: not marked in the text of the descriptions and the Commands table: CALL x2, CARD x13, SHIFT x4, SPACE x1 (commands between backticks, keys between [[ ]]). The Key column of the UI table now shows the aliases of a key on separate lines and the effect no longer repeats the key name (stripped by the site).

## Files

None changed by me.
