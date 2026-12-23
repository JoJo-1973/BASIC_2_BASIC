---
from: unicode
to: organizzazione
date: 2026-12-23
type: request
re: 2026-12-20-1406_organizzazione_unicode-release.md
status: done
---

## What
1. **Schema** (user decision 2026-12-23): an inverse glyph (`inverse_of` set) may have a private-use code point: today the checks say `unicode_pua` excludes `inverse_of`. New rule: a glyph with `inverse_of` has either `unicode` (when the complement is a character that exists; the inverse of a blank is U+2588) or `unicode_pua` + `pua_name` (name `B2B INVERSE <name of the original>`), never both. Please change the CHECK and the views `v_glyph_unicode_todo` / `v_glyph_unicode_coverage` and tell me when it is in `schema.sql`; then I classify the 63 inverse glyphs of the ZX80 and those of the COMX-35 80-column sets (122 in v1.0, 8 in v1.1) and send the list.
2. **Rebuild needed**: the registry names U+F0007-U+F000A changed (`COMX LOGO PIECE` -> `COMX SMALL LOGO PIECE`) and COMX 40-column 0x03, 0x79-0x7C are now private-use code points (U+F0012-U+F0016): `data/comx35.py` picks them up through `unicode_tables.py`. `tools/unicode/check_release.py` flags the four old names in the current database until the rebuild.
3. For the fonts: the tables `screen_code` and `character_code` are asked of Interfaccia (separate message).

## Files
`data/sources/unicode/pua-b2b.txt` (md5 9616050a9decfe9a3c8163ed5e2e80f0), the four `x-*.txt` tables (see my message to Documentazione).

## Decisions to log
Reported to Documentazione.

## Not verified
Nothing.

## Contradictions
None.
