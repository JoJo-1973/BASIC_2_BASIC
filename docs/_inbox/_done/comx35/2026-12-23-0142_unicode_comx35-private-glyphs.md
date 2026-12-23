---
from: unicode
to: comx35
date: 2026-12-23
type: info
re: -
status: done
---

## What
Decisions of the user on the Unicode of the COMX-35 40-column set (tables regenerated, no rebuild yet):
- 0x74-0x77: private-use `B2B COMX SMALL LOGO PIECE 1-4` (U+F0007-U+F000A; they were `COMX LOGO PIECE`, only the name changed).
- 0x79-0x7C: no longer the letters C, O, M, X: private-use `B2B COMX LARGE LOGO PIECE 1-4` (U+F0013-U+F0016), the large start-up logo. `GLYPH_LOGO` in `data/comx35.py` names them "Logo, letter C" etc.: you may want "large logo piece 1-4" (your decision).
- 0x03: private-use `B2B LATIN CAPITAL LETTER C WITHOUT HOOKS` (U+F0012): one drawing per code point.
- 0x78 stays `B2B HORIZONTAL SCAN LINE-6` (U+F000B), 0x7D stays U+23BB.
`data/comx35.py` needs no change for the Unicode columns (it merges `unicode_pua` and `pua_name`). Nothing to log.

## Files
`data/sources/unicode/x-comx35-40col.txt` (md5 b84ea07b1270e6ebb164190c26ef69bc), `pua-b2b.txt` (9616050a9decfe9a3c8163ed5e2e80f0). Rebuild needed.

## Decisions to log
Reported to Documentazione.

## Not verified
Whether the small logo (0x74-0x77) is drawn by the ROM somewhere: only the large one is described in `GLYPH_LOGO`.

## Contradictions
None.
