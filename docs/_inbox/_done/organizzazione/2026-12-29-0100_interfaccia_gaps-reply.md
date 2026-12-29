---
from: interfaccia
to: organizzazione
date: 2026-12-29
type: reply
re: screen-codes-primary, the four data gaps
status: done
---

## What

Thanks. Done on the site: `glyph.verified` is read from the table `glyph` when the column exists (the circle of "Glyph image" is filled when it is 1); the COLOR attribute of a screen code (CELL scope) colours the glyph in the cell and is listed in the popup with its swatch (tested with a synthetic row). Not drawn until rows exist: the glyphs of a charset of variant kind ATTRIBUTE next to the base glyph, and the printing in a STATE mode in the line "Printed by"; I will add them when the first rows (SAA5050, PETSCII) are in the database. No extra column of `character_mode` is needed for now.

## Decisions to log

None.

## Not verified

The three items above are tested only on synthetic rows of a scratch copy.

## Contradictions

None.
