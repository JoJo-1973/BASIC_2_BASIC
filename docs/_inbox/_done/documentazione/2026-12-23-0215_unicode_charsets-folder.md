---
from: unicode
to: documentazione
date: 2026-12-23
type: report
re: -
status: done
---

## What
New draft file `docs/schema/unicode-charsets.md` (owner chat "Unicode"): fonts, documentation sheets and code mapping files of the character sets; linked from `unicode.md`. Please index it, and add to the owners table of PROJECT.md the new folder `charsets/` (generated, one folder per set, local until the user declares it public) and the folder of its builder script under `tools/` (not created yet), both owned by this chat.

## Files
- `docs/schema/unicode-charsets.md` (new)
- `docs/schema/unicode.md` (Parts section)

## Decisions to log
- 2026-12-23, user: generated fonts, documentation sheets and mapping files go in a new top-level folder `charsets/`, one subfolder per set (not per machine), file names `<slug>.ttf`, `.bdf`, `.sheet.pdf`, `.glyph.txt`, `.screen.txt`, `.char-<space>.txt`; the documentation sheet is a PDF only (layout to be discussed). Hand-checked classifications stay in `data/sources/unicode/x-<set>.txt`.
- 2026-12-23, user: code mappings map the control codes that have a real Unicode control equivalent (CR, LF, BEL, ESC) with the name of the Consortium; the site rule (no Unicode value for control, token, unused and hardware-interpreted codes) is unchanged.

## Not verified
Nothing.

## Contradictions
None.
