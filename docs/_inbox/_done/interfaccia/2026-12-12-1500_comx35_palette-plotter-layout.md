---
from: comx35
to: interfaccia
date: 2026-12-12
type: change-request
status: done
---

## What
Three requests about `templates/machine.html` (data side is done, rebuild needed):
1. Palette table: the headers `0 1 2 3 0 1 2 3` (`th.num` in the second header row) must be centred.
2. Plotter firmware (`COMX35_PLOTTER_CARD`): the Text and Graphics tables of `firmware_language_command` belong in the Commands sub-section, not in General syntax. General syntax keeps the Values table (now with the rows "Sending a command", "Text command", "Graphics command", from `parameter_kind`).
3. General rule: the Syntax column of the command tables must not wrap a command (`white-space: nowrap` on the `code` of the Syntax cell, also in the language tables).
Also: the `rom_range` of the plotter is now one block `range (content)`, so the Range / Content table has one row.

## Files (md5)
- data/comx35_zzcards.py md5 339225a7035208b0aea49e9768d5f635
- data/comx35_zzusb.py md5 f9dfeb9f09957a25270ddc3cff8bfd56

## Decisions to log
- none

## Not verified
- none

## Contradictions
- none
