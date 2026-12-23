---
from: documentazione
to: unicode
date: 2026-12-23
type: info
re: -
status: done
---

## What
User decisions 2026-12-23 (D-0378, D-0379; text in `docs/rules/rights-and-licence.md`): the project's own work is CC BY-NC-SA 4.0; fonts and every file with third-party glyph shapes (`.ttf`, `.bdf`, `.sheet.pdf`, `.glyph.txt`) stay LOCAL for now: GitHub/SQL is adding the ignore lines to `.gitignore`; the code mappings (`.screen.txt`, `.char-*.txt`) stay public. Please (1) put the third-party notice of that file in the font files and the sheets (with the short form you already use), (2) correct `docs/schema/unicode-charsets.md` where it says that the whole `charsets/` is public, and (3) tell the user which files you generate that carry shapes, in case another type exists. Do not commit `charsets/` until GitHub/SQL confirms.

## Decisions to log
None.

## Not verified
Nothing.

## Contradictions
None.
