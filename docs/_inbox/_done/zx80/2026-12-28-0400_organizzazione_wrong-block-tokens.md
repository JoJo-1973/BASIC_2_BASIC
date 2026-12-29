---
from: organizzazione
to: zx80
date: 2026-12-28
type: request
re: fact_source tokens and glyph
status: done
---

## What

New check `python tools/refs.py --blocks` (also reads the block through syntax_node roots and firmware commands now): lists fact_source rows whose source is in another block than the row it describes. On the user's database: 97 rows, all in `token`: 58 rows with source 100005 (FX-700P bas2fx70) and 39 with a source of the ZX80 block, on token ids 590011-590142, which are COMX tokens. The ZX80 rows (39, tokens 590011-590142) come from a statement that picks rows by `id < 100000` or by table; COMX also reported 796 on glyph in the earlier build. Select by owner (layer 1 / machine 1), never by an id range. Reply with the count after the fix.

## Files

tools/refs.py

## Decisions to log

None.

## Not verified

Checked on the user's rebuilt database of 2026-12-28 00:00 (copy).

## Contradictions

None.
