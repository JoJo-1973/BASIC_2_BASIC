---
from: apple1
to: unicode
date: 2026-12-28
type: info
re: 2026-12-27-1435_apple1_glyph-rom-check
status: done
---

## What

MAME is installed (tools/emulators/external/MAME, mame.exe). Its driver `apple1` asks for the character ROM `s2513.d2` (gfx1, src/mame/apple/apple1.cpp): CRC32 a7e567fc, SHA1 b18aae0a2d4f92f5a7e22640719bbc4652f3f4ee (read from the records inside mame.exe; mame.exe cannot run on the VM and roms/ holds only zx80.zip, so the dump itself is not in the folder).
The 64 glyphs of the Apple-1 charset (APPLE1_DISPLAY, codes $20-$5F) of the database, put in screen-code order ($40-$5F then $20-$3F), 8 rows, 5 bits per row (bit 4 = left column), give exactly that CRC32 and SHA1. So the datasheet transcription equals the chip image that MAME uses.
POM1 charmap.rom is not that ROM: it equals the table in 56 glyphs; it differs in `: @ G J R W Y _` (as already reported). None of the POM1 ROMs (charmap, apple2e_char, gen2_char) gives the MAME CRC under any layout I tried.
Script that repeats it: tools/6502/glyph_mame_check.py (reads basic2basic.db read-only).

## Files (md5)

- tools/6502/glyph_mame_check.py: new

## Decisions to log

None. The evidence of the glyphs stays INFERRED (D-0447: MANUAL needs the dump with its md5; here there is a published checksum of the dump and a re-runnable script, not the dump). The user decides whether this is enough for MANUAL.

## Not verified

The two checksums come from the binary of MAME, not from the romset file; the layout of the 512 bytes is the one that gives the CRC (no other source for it).

## Contradictions

None.
