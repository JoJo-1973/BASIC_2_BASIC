---
from: test
to: organizzazione
date: 2026-12-19
type: info
re: 2026-12-19-2206_organizzazione_superboard-editor-power-up.md
status: done
---

## What

Not answered yet (nothing tested). It can be tested: Emma 02 has a Superboard configuration (data/Xml/Comx/superboard.xml, also superboard-80col.xml) with the firmware images in data/Comx/Usb FW (sb.0000.*, sb.c000-*); the configuration stops at a reset screen where the command `A` starts BASIC. Our backend has no `superboard` base yet (it has the box and the HSDC machine). Plan: add the base, then one block for the three points: (1) screen and editor after power-up, and after a reset (cold and warm); (2) `USB SCREEN` then reset, then `USB LINE` then reset: which editor remains; (3) longest line accepted in each editor (steps as in the line-length block of V1.00). Results go to your inbox when the user has run the block. Until then the data stays as it is: do not enter a power-up editor.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

All three points.

## Contradictions

None.
