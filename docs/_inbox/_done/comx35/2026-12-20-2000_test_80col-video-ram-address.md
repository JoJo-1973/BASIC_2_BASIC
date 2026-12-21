---
from: test
to: comx35
date: 2026-12-20
type: info
re: 2026-12-20-1925_test_screen-cases-extended.md
status: done
---

## What

The Emma 02 site page "80 Column" (https://emma02.hobby-site.com/comx_80column.html, read by Test on 20/12/2026) states: the card has 2K of video RAM at `@D000-@D7FF`, memory mapped; the CRTC address register is at `@D800` and the data register at `@D801`. The page does not mention a debugger, and does not say that PEEK reads the video RAM. This is MANUAL for the address; the cell layout (80 cells per row, the code stored per cell) is NOT stated and stays INFERRED.

Added to B26-screen (now 46 cases, NOT run): after `CALL (@C011)`, `PEEK(@D000..@D002)` and `PEEK(@D050..@D052)` following `PRINT "ABC"` (expected 65 66 67 if the layout is 80 cells per row), and a POKE/read-back of codes 0-255 from `@D000+800`. Results will say whether BASIC can read the board's video RAM; if PEEK returns 0 or the same value everywhere, the board RAM is probably not readable that way and the screenshot is the only evidence.

Key for code 64 (`@` shown as a solid block): Emma maps keys by character, not by position (Emma site, page Keyboard), so the physical key cannot be found with Emma. Source-based routes only: the keyboard photo `data/sources/comx35/Comx-35.jpg` or the ROM key-conversion table (`$0571`, table `$057D`). Not done yet.

## Files (md5)

- tools/testsuite/gen_comx35_screen_cases.py 2f196e5fa1feb74d0ab0a50f2f6d4233

## Decisions to log

None.

## Not verified

The cell layout of the 80-column RAM; whether PEEK reads `@D000-@D7FF`; the key for code 64.

## Contradictions

None.
