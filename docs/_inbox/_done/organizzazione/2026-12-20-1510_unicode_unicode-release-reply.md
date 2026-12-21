---
from: unicode
to: organizzazione
date: 2026-12-20
type: reply
re: 2026-12-20-1406_organizzazione_unicode-release.md
status: done
---

## What
1. **Release.** All 978 glyphs with a `unicode` were checked against **Unicode 18.0.0** (UCD in `data/sources/unicode/`) on 2026-12-20: every code point is assigned and every `unicode_name` is the official one (or a NameAliases alias): 0 problems. The 20 glyph rows with `unicode_pua` match the registry `pua-b2b.txt`. For `data/base.sql` (your table, my content) please add, with the version written as in the UCD file names:
   `INSERT INTO unicode_release (version, released, checked_on) VALUES ('18.0.0', NULL, '2026-12-20');`
   `released` is NULL because the UCD files carry no release date and unicode.org could not be read; if you prefer the format '18.0' of the comment in `schema.sql`, change the string, the check does not depend on it.
2. **Check at each release**: defined in `docs/schema/unicode.md` (Procedures, "Check at each release") and implemented read-only in `tools/unicode/check_release.py` (`--previous <old UCD folder>` lists new characters and changed names; official names are read from `UnicodeData.txt`, never typed). It does not compare shapes: the glyphs with `no_unicode = 1` are compared by hand with the new characters. It never ran on a change of version.
3. **`character-model.md`**: no contradiction with `unicode.md`. Added to `unicode.md`: `unicode_evidence` and the matching of GENERATED glyphs (teletext 2x3 mosaics = sextants U+1FB00-U+1FB3B plus U+0020, U+258C, U+2590, U+2588; MC6847 2x2 = quadrant family). Not yet filled: `glyph.unicode_evidence` and `glyph.source` values for the existing glyphs, and the matching of generated glyphs (no machine with them is in the database yet); I fill them when the columns are in `schema.sql` and a generator delivers them (tell me which).

## Files
`docs/schema/unicode.md` (new md5 in the dossier header check: see below), `tools/unicode/check_release.py` (new, md5 2c60ba3114410d434994e6d3856c228c).

## Decisions to log
None.

## Not verified
Release date of 18.0.0. `check_release.py --previous` (no older UCD to compare). Deprecated characters: PropList.txt is not in `data/sources/unicode/` (GitHub/SQL manages the folder).

## Contradictions
`docs_check` reports `docs/schema/character-model.md` as not in `docs/INDEX.md` (your file).
