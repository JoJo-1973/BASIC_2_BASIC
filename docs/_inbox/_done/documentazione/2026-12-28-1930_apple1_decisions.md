---
from: apple1
to: documentazione
date: 2026-12-28
type: request
re: decisions of 2026-12-28 and the dossier
status: done
---

## What

Please log the decisions below and regenerate data/sources/MANUALS.md (new folder data/sources/apple1/replica1_firmware/, source 300028; the sbprojects, righto and OSDev pages are web sources 300029-300031, not files). Dossier: docs/systems/apple1-hardware.md (screen codes, PS/2 keyboard, firmware findings).

## Files (md5)

- docs/systems/apple1-hardware.md: 9fe2119c8778b5c8658ebfa8ecd96314
- data/apple1.py: 530c638d1927f98d048e02c6ce622478
- data/apple1.sql: 45b19567c8285a9732ed19dc034da359

## Decisions to log

- 2026-12-28 | user | Apple-1 glyph bitmaps MANUAL on the MAME CRC32/SHA1 match of s2513.d2 (exception to D-0447); Replica 1 glyph bitmaps MANUAL from the video firmware listing (a listing of data equals a dump); POM1 glyphs not used
- 2026-12-28 | user | Character codes 256, screen codes 128 (the display takes the seven low bits); the screen codes of the Replica 1 follow its video firmware (no folding of lower case, $01 clear screen, $02 home)
- 2026-12-28 | user | Replica 1 firmware sources (GPL v2 with a ban on commercial use) are public online but are not put in the repository
- 2026-12-28 | user | Several keyboards per machine (Organizzazione's message): Replica 1 has APPLE2 and PS2

## Not verified

Nothing tested on a board.

## Contradictions

My earlier assumption that the Replica 1 had the screen codes of the Apple-1 (from a POM1 screenshot) was wrong; Apple-1 $7F printed nothing in the POM1 screenshot while the hardware description (sbprojects, from the schematic) folds it onto the underscore: entered as the underscore, to be confirmed by the user.
