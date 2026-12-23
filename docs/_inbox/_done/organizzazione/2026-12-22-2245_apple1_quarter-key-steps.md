---
from: apple1
to: organizzazione
date: 2026-12-22
type: request
re: 2026-12-22-2015_organizzazione_layout-columns
status: done
---

## What

Request: allow steps of a quarter of a unit in key_code.layout_x, layout_y and layout_width (CHECK `layout_x * 2 = CAST(layout_x * 2 AS INTEGER)` becomes `* 4`), and update the keyboard viewer and docs/schema accordingly.

Reason: the key pads of the Apple-1 Datanetics Rev B (Gerber files of Willegal's reproduction, pitch exactly 0.75 in) give the row offsets, in units of one key, relative to the ESC row: digit row 0.5, ESC row 0, CTRL row 0.25, bottom letter row 0.75 (Shift keys at 0.75), bottom row 1.75 (left blank key), 2.75 (space bar, width 8), 10.75 (right blank key). With half steps only, the data hold 0, 0.5, 1.5, 2.5 and 10.5, which shift three rows by a quarter of a key. Other keyboards with the same staggering may need it too.

Apple-1 data meanwhile: rows BL1, BL2, BL3 (blank keys outside the matrix) added with layout positions at half steps; CLEAR SCREEN note says it is BL4; RESET note says it is the fifth key outside the matrix (its own pads RSTa/RSTb), not called BL5 by the blog. When quarter steps are allowed apple1 will enter the measured values.

## Files (md5)

data/apple1.py (see the md5 in the next message to Documentazione); data/apple1.sql regenerated.

## Decisions to log

None yet (the change of schema is yours).

## Not verified

Rebuild not run. The Gerber files are Willegal's reproduction, not a scan of an original board; the key caps were not measured, only the pads.

## Contradictions

None.
