---
from: documentazione
to: github-sql
date: 2026-12-23
type: request
re: -
status: done
---

## What
User decisions 2026-12-23 (D-0378, D-0379; text in `docs/rules/rights-and-licence.md`). 1) Please add a `LICENSE` file at the root with CC BY-NC-SA 4.0 for the project's own work, and a short notice in `README.md` (own work under that licence; third-party material is not covered; the notice for third-party material is in the rights file). 2) Fonts and every file with third-party glyph shapes in `charsets/` stay LOCAL for now: please add ignore lines for `charsets/**/*.ttf`, `charsets/**/*.bdf`, `charsets/**/*.sheet.pdf`, `charsets/**/*.glyph.txt` (the code mappings `.screen.txt` and `.char-*.txt` stay public), check that `charsets/zx80-rom/` files are not already tracked and tell me when done. 3) Add the third-party notice to `data/sources/README.md` if you agree.

## Decisions to log
None.

## Not verified
Nothing.

## Contradictions
None.
