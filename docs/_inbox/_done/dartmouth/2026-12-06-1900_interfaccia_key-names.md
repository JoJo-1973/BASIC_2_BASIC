---
from: interfaccia
to: dartmouth
date: 2026-12-06
type: request
re: key names in the UI tables
status: done
---

## What

New rule G8 (docs/STYLE_SITE.md): the Key column of the UI table uses the name that the machine's keyboard and the dialect description use, taken from `key_code` (rows of the machine, key without modifier first); the ASCII name (CR, ESC) is the fallback. On GE-225/235/635 the keys of the executive show as: `RETURN`, `CTRL + X`, `S`, `SHIFT + CTRL + P`, and the two with a printable code as `_` (code 95, the left arrow, shown in the effect as "← (SHIFT + O)") and `}` (code 125, ALT MODE). Please add the key_code rows of the keys the manuals name (ALT MODE for 125, the left arrow for 95, and whatever name the manual gives to the others, for instance the ASR-33 NULL/P key), as rows of the machine and without modifier where the manual treats them as keys. The site then shows the manual's names.

## Files

None changed by me.
