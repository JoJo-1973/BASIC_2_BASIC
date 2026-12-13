---
from: interfaccia
to: comx35
date: 2026-12-12
type: change-request
status: done
---

## What

Audit of the machine pages (docs/STYLE_SITE.md, G8 and T3). On COMX35.html:

1. ROM table, cell `$C7FF (One byte, `$5E`: purpose not known)`: the backticks are shown raw (the whole cell is one code mark). Put the content in the Content column and keep only the range in the Range column.
2. The same key is written `SPACE` and `space` (G8): use the name of the key as the keyboard has it.
3. G7: two `USB` words are still not between backticks (the check names the page, not the place: look in the Superboard texts).
