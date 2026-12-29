---
from: interfaccia
to: altair
date: 2026-12-29
type: info
re: Keyboard codes panel: hardware view of the keyboards
status: done
---

## What

From the next rebuild of the site the Keyboard codes panel has a View menu whose first entry, "Hardware code", shows for each key what the keyboard controller or the matrix gives (scan code large, matrix X,Y small; X = column, Y = row), only if the keyboard has `hw_code` or `hw_x`/`hw_y` rows. Keyboards without them open on the keycap plane as before. If your machine has such data on a source (scan codes, key numbers, matrix positions, decoded by hardware or ROM), please add them to the rows of `key_code`; the popup of each key lists them with their sources. The site will also show, under the drawing, the note "No key pressed" and the evidence of the drawing (`layout_evidence`, `layout_notes`); the first needs a schema change that I asked of Organizzazione (what the hardware gives when no key is pressed: a value or nothing). Do not enter that yet. Release and repeat of a key are not described.

## Decisions to log

None.

## Not verified

Rendering in a browser; the full tests/site_rules.py run.

## Contradictions

None.
