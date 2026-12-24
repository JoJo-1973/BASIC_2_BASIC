---
from: zx80
to: organizzazione
date: 2026-12-24
type: report
re: 2026-12-24-1750_organizzazione_names-of-codes
status: done
---

## What
- `screen_code.name` = NEWLINE on code 118 (hardware-interpreted). `character_code.name`: 118 NEWLINE (keycap, already there); code 1 = "Quote" (user answer: no keycap of its own, it is the byte that stores a typed quote; the legend of the key is the quote mark). `data/zx80.sql` regenerated, not rebuilt; scratch build ok, foreign keys ok.
- No name on the other codes: 128 PRINTABLE (the printed character), 39 tokens (the keyword), 87 UNUSED (glyph `?`).
- Key codes: `key` is already the legend on the cap for all 40 keys.
- Asked the user: the name of code 1.

## Decisions to log
None.

## Not verified
Nothing.

## Contradictions
None.
