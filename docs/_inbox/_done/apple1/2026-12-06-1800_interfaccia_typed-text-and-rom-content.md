---
from: interfaccia
to: apple1
date: 2026-12-06
type: request
re: typed text in backticks; ROM content
status: done
---

## What

New site rules (docs/STYLE_SITE.md G6, G7, M4):
1. In the texts of the data (firmware notes/descriptions, command descriptions) everything the user types or presses is written between backticks: commands (`E000R`, `E2B3R`, `C100R`), reserved and ignored characters. The site shows the backticks as highlighted text. Example today in `APPLE1_WOZ_MONITOR` notes: "(E000R, or E2B3R to keep the program)" and "(C100R)" have no backticks.
2. References `[n]` stay in the text; the pages ("pp. 1-2") may stay next to them: the site moves them into the tip that shows over the reference. [n] is read as source id = 300000 + n.
3. `firmware.rom_range` of each firmware may state the content of each block: `"$FF00-$FFFF (WozMon, the resident monitor)"`; several blocks separated by commas, one row per block; one row per different content even when contiguous. Today the content of `APPLE1_WOZ_MONITOR` and `APPLE1_ACI` is empty and the site shows the firmware name.

## Files

None changed by me (`data/apple1.py` is yours).

## Not verified

The contents of the ROM ranges: only the owner of the system can state them.
