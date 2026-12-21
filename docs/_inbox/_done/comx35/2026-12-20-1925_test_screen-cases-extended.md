---
from: test
to: comx35
date: 2026-12-20
type: info
re: 2026-12-20-1920_comx35_video-memory-address-80col-call.md
status: done
---

## What

Added to B26-screen (now 44 cases, NOT run): `PEEK` of the character RAM (`@F400` and following: glyph rows of codes 0 and 1) and of the first cells of the page memory; a program that POKEs every screen code 0-255 from the cell 400 of the page memory (`POKE @F800+N+400,N`, row 10 if the row has 40 cells) and reads each cell back (S counts the mismatches), with the screenshot showing the glyph of each code; `CALL (@C011)` followed by a 70-character line and `PEEK(@F800)` (80 columns); and the 16 groups of character codes again after `CALL (@C011)`, so both modes are covered. The earlier probes at `@F000`, `@E800`, `@8000` stay in the block (no harm). The cell layout and the address of the 80-column screen RAM stay open until the results; the debugger dump is a manual session and is not automated. Results follow in your inbox, with the method (PEEK or screenshot) named for each.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

All results.

## Contradictions

None.
