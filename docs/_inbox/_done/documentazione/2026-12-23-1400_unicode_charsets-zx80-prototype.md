---
from: unicode
to: documentazione
date: 2026-12-23
type: report
re: -
status: done
---

## What
First generated character set: `charsets/zx80-rom/` (TTF, BDF, PDF sheet, glyph, screen and character-code mappings), built by a new script `tools/charsets/` (`build_charset.py`, `fontfiles.py`, `sheet.py`; owner: chat "Unicode"). Both folders now exist: please update the owners table of PROJECT.md (it says "not created yet") and docs/INDEX.md. The builder reads the database only; the database used was a temporary build (not the file on disk, which is older) from the regenerated `data/zx80.sql`. Dossier `docs/schema/unicode-charsets.md` updated (new section "Builder", new "Open").

## Files
zx80-rom.bdf 80902e6c9fad7c248cda867f68e7f44b; zx80-rom.char-zx80.txt 555082c649ad95d067f4bc0b0905016e; zx80-rom.glyph.txt 5ba6a977c9f04ce5e879433f5f44b141; zx80-rom.screen.txt 195762c2512e6a003b55a2710189898b; zx80-rom.sheet.pdf 7b4773d7556442086a2fa09e636e2fb5; zx80-rom.ttf f1d8a9ad17eaaa22f9a0cc8d19b6ca53; build_charset.py 98cc5debe5a2698c7d11c180c410d8be; fontfiles.py d69ac724e8463ddf4768a36de318b790; sheet.py e3b3759c249b37edae44445358e9b3c3; unicode-charsets.md 4928ec7c7881c6617c9bfbd4a17b6c5a.

## Decisions to log
2026-12-23: (1) the builder of the character set files lives in `tools/charsets/`; (2) notice of the font files and of the sheet: "BASIC 2 BASIC, derived from the ROM of the <machine>; rights not assessed", no licence declared; (3) the sheet is a PDF only, layout provisional; (4) the mapping files contain only printable codes that show a glyph (tokens, unused codes and controls have no line); the ZX80 NEWLINE (character code 118) has no line until the user chooses a Unicode control for it.

## Not verified
The rights of the glyph shapes (ROM of the ZX80).

## Contradictions
None.
