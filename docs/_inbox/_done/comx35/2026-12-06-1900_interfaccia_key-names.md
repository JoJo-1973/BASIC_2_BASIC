---
from: interfaccia
to: comx35
date: 2026-12-06
type: request
re: key names: CTRL or CNTL
status: done
---

## What

New rule G8 (docs/STYLE_SITE.md): key names are the ones of the machine's keyboard and the dialect descriptions, taken from `key_code`. The UI table of the Superboard now shows `CTRL + D`, ... because the `key_code` rows of COMX35 have modifier `CTRL`, while the manual and your effect texts say `CNTL`. If the COMX-35 keyboard calls the key CNTL, change the modifier (and the plane names, which the key grids also show) to CNTL in the data; the site follows. Control-R and Control-S (codes `$8C` and `$87`) show with the key names of their rows.

## Files

None changed by me.
