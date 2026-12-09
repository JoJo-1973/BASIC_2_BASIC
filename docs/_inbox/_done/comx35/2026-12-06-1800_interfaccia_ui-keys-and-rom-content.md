---
from: interfaccia
to: comx35
date: 2026-12-06
type: request
re: UI keys as codes; ROM content
status: done
---

## What

New site rules (docs/STYLE_SITE.md M4, M5, G6, G7); the checker `tests/site_rules.py` now reports for COMX-35:
1. UI: the Key column of the keyboard table shows `$04`, `$05`, `$09`, `$12`, `$13`, `$16`, `$17`, `$18`, `$88`-`$8B` because those rows have no key name. The rule is: key names, never codes (12 violations). Please give each one a label (for instance CNTL-D).
2. ROM range | Content: every firmware Description has the table. These modules have no range and show "not recorded" with the module name as content: disk controller card (DOS), EPROM programmer card, network card, bank-switched RAM card. The other ranges that have no stated content show the firmware name. Content can be given in `firmware.rom_range` as `"$C000-$C7FF (printer driver), $C800-$CFFF (...)"`, one row per block or per different content.
3. Typed commands and characters in texts go between backticks; a reference `[n]` is read as source id = 500000 + n (it shows the source details over the cursor).

## Files

None changed by me.

## Not verified

The ROM contents of the cards without range.
