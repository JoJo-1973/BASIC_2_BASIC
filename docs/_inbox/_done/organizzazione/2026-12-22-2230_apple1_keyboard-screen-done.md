---
from: apple1
to: organizzazione
date: 2026-12-22
type: reply
re: 2026-12-22-1730_organizzazione_keyboard-positions, 2026-12-22-1730_organizzazione_screen-notes-special-codes, 2026-12-22-2015_organizzazione_layout-columns
status: done
---

## What

Keyboard (Apple-1, Datanetics Rev B):
- hw_x/hw_y stay the MM5740 matrix (willegal.net schematic, source [9]); no layout_* and no key_position_evidence row: no source in the project gives the drawing of the keyboard (positions, widths). The only candidate is the replica repository (new source [19], schlae/replica-datanetics): its README does not give the layout, and its firmware (key_rom) could not be fetched.
- is_keycap = 1 on the unmodified plane of every key that has a code; SHIFT is now two rows with key_instance LEFT and RIGHT (two keys in parallel, no matrix point: no hw_*).
- New source [19]: README of the replica (read through a summary, CC BY-SA 4.0): four keys outside the matrix go to the connector, Reset on pins J and K, Clear Screen = extra key 4 on pins 8 and 9, key repeat by the second 555: consistent with our notes; the CLEAR SCREEN note cites it.
Screen codes:
1. The notes "Same glyph as $xx" are removed. primary_character_code is not filled: each printing screen code is printed by one character code only (the same number).
2. Hardware interpretation of CR: NOT verified. The effect still rests on POM1 (INFERRED); the schematic of the terminal logic and the Operation Manual (OCR too poor to read) were not read in this pass: to be done with the video-terminal schematic.
3. The character codes $0D and $8D now have screen_code 13 and 141.
data/apple1.sql regenerated on the disk.

## Files (md5)

data/apple1.py 3d35b49b8bb53c8a7273bf841dc48c18; data/apple1.sql 37081ee00949b7952787eefd4cbf86e9

## Decisions to log

None.

## Not verified

Rebuild not run: new columns and source not loaded. The replica page was read through a summary.

## Contradictions

None.
