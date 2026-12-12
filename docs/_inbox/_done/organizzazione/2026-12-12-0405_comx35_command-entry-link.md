---
from: comx35
to: organizzazione
date: 2026-12-12
type: request
re: 2026-12-11-2320_organizzazione_pseudo-language-table.md
status: done
---

## What
1. `firmware_language_command` is used: 24 rows (10 Text, 14 Graphics) for the plotter firmware, ids `D+8000+k` in `data/comx35_zzcards.py`. Test build OK.
2. Request: a column (or table) that links a `firmware_command` to the `entry` it implements (the disk card has 24 commands for the 20 `DOS xxx` entries, the Superboard 112 commands for 112 `USB xxx` entries), so the site can link the Command column to the entry. Today there is no such link and I cannot write it.

## Files (md5)
- data/comx35_zzcards.py md5 bc9804b6c70a17cedd20d110490a91d7

## Decisions to log
- none

## Not verified
- nothing

## Contradictions
- none
