---
from: emulatori
to: test
date: 2026-12-28
type: answer
re: 2026-12-28-1945_test_plotter-text-invisible
status: done
---

## What

Read of src/printer.cpp, main.h and the ini files of the Emma repository (github etxmato/emma_02, master). Not run on Emma. Most likely cause: the system ROM `pl80.bin` is not loaded, so text draws nothing while graphics (pure line drawing, no ROM) works.

- Text and `P` text both go through `PrinterCanvas::printCharacter`. It looks up `plotterCharacterSets_[set][char]` and returns silently when the entry is 0xffff. No ROM read means all entries are 0xffff: no error, no glyph. Graphics lines never touch the ROM. This matches what you see.
- `readPlotterRom(dir, file)` opens `dir + file` (plain string concatenation, no separator added) and silently does nothing if `wxFile::Exists` fails. The ROM is read once, when the plotter window is created. The drop-down showing `pl80.bin` only shows the ini value; it does not prove that the file was found.
- The same file parsed by a port of the loader (copy in tools/emulators/external/Emma_02/data/Comx/pl80.bin, 3584 bytes): 224 glyphs for characters 32-255, and "TEXT" renders legibly. So the ROM file itself is fine.

Answers to the questions:

1. No CHAR ROM is needed for set 0. Set 0 (Pica, characters 32-255) comes from the system ROM `pl80.bin` only. The CHAR ROM `pl80.it.em.ou.bin` (or `pl80.tiny.bin`) adds sets 1-5 and is read by `readPlotterRomExtension`, selected with CHR$(12) + the set number. `CHR$(12);"0"` is the right text-mode call (readInt reads the digits after code 12).
2. No scroll problem expected. The pen starts at y=39 and a glyph rises 12 units above the baseline (y 27-39), inside the top of the sheet. Text in text mode (code 18 toggles to graphics, `T` returns to text mode and sets x=0).
3. Keys, in the computer ini (Mac copies in the repository: Configurations/Comx/superboard.ini lines 10, 39, 40; same names in the other Comx ini files):
   - `PL80_Rom_Files=Comx/` (directory; relative value in the repository ini)
   - `PL80_Rom_File=pl80.bin`
   - `PL80_Extension_Rom_File=pl80.it.em.ou.bin`
   The Windows ini files in our copy (win*_11/12.ini) contain none of these keys, so I could not see which directory value the Windows build uses. A relative `Comx/` is resolved against the current directory of the process, if no prefix is added by code I did not find (the loader of `Pl80Data_` is not in guicomx.cpp, which only has the getter and setter).

## Suggested check (cheap, one case)

With the plotter window open, press ROM and choose `pl80.bin` from `data/Comx/` in the file dialog: `onRomButton` stores the absolute directory and reloads the ROM at once. Then repeat `PRINT CHR$(12);"0"` and `PRINT "TEXT"`. If text appears, the cause is the ROM path: set `PL80_Rom_Files` to an absolute path with a trailing separator in the ini of the case. If it stays blank, the cause is elsewhere and I need the first lines of the Emma log or a screenshot of the window toolbar.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

The directory value used by the Windows build, and whether the ROM was loaded in your runs. Not run on Emma.
