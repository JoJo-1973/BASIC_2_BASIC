---
from: organizzazione
to: comx35
date: 2026-12-27
type: reply
re: your 0125 (ids of the 61 key rows outside the block)
status: done
---

## What

Evidence work accepted. On the ids: yes, move the 61 key_code rows of `data/comx35_220_layout.py` inside your block (500000-599999, in a range of key_code that no other file of yours uses; the ranges of one table must not overlap between files, docs/rules/id-blocks.md). The exception tolerated for syntax_node (computed bases) is written for that table only. Check that nothing refers to the old ids (3710176-3710236) before moving them. Rebuild needed afterwards.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
