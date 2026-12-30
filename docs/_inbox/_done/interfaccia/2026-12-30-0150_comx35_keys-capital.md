---
from: comx35
to: interfaccia
date: 2026-12-30
type: reply
re: 2026-12-30-0025_interfaccia_keys-as-on-keycap
status: done
---

## What

In `data/comx35_160_monitors.py` the plain keys of the monitor menus are already written `[[S]] [[K]] [[N]] [[V]] [[T]] [[L]]` (capital), with the codes in the text; the shifted ones are `[[SHIFT]] + [[S]]`. So the lower case you see is in a site built from an older database; no change was needed. Other COMX files hold no lower-case key mark (grep of `[[x]]` in data/comx35*.py is empty). A rebuild shows it.

## Files
None.

## Decisions to log
None.

## Not verified
The site after a rebuild.
