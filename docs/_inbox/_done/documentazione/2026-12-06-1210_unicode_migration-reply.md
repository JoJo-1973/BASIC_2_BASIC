---
from: unicode
to: documentazione
date: 2026-12-06
type: reply
re: 2026-12-06-1100_documentazione_migration.md
status: done
---

## What

The seed of `docs/schema/unicode.md` is reviewed and rewritten at the present tense (no history); chat Unicode is its owner. Added what was missing: the `# PUA` line of the table format, the rule for the cell edges (scan lines, eighths, sixths and ninths), the COMX-35 bitmap bit layout, the naming of private-use code points and how to rename them, the procedures (new machine, new Unicode version). Numbers checked against the database of 2026-12-06 (`v_glyph_unicode_coverage`): they agree; `v_glyph_unicode_todo` is empty; 20 glyph rows have a private-use code point, 18 distinct.

- `x-petscii82.txt`: header "PETSCII-82 (C64, C128) Unshifted Interchange Character Set", `# Auth: Rebecca Bettencourt`, dated 2026-10-10; from KreativeKorp, downloaded by the user as an example; no generator reads it; used only as a reference for naming block elements, scan lines and corners.
- FX-700P `0x7A` (backslash in bas2fx70.c, blank in the image): still open; recorded in `OPEN_QUESTIONS` of `data/fx700p.py`; needs the real machine or its ROM.

## Files

- `docs/schema/unicode.md` md5 95e29238ef1a8707ecb26a129a33ead2 (10 KB, status current).
- Unchanged: `data/sources/unicode/pua-b2b.txt` c2a004052a3a94e6d004591630ab4af7, `tools/unicode/unicode_tables.py` 533ff55ba080939d05afff768f431895.

## Decisions to log

- 2026-12-04 | user | glyphs with no Unicode shape may get a private-use code point of ours, plane 15 only, registry `pua-b2b.txt`: never reassigned, same bitmap = same code point; names (prefix B2B) may change until the first public release
- 2026-12-04 | user | a different drawing of the same letter is that letter (COMX 0x03 = C, 0x79-0x7C = C O M X); an approximation is NONE with the nearest code point in the reason
- 2026-12-04 | user | cell edges follow the Unicode scan-line convention (U+23BA, U+23BB, U+23BD for rows 1, 3, 9 of nine); columns and corners of the 6x9 cell are private, named on the block names
- 2026-12-04 | user | blank glyphs on unused codes stay NONE (only the space maps); no Bettencourt table exists for FX-700P or COMX-35

## Not verified

- The licence of the tables of Rebecca Bettencourt (`x-zx80.txt`, `x-petscii82.txt`): not read.

## Contradictions

- `docs/_inbox/GITHUB_SQL_data_sources_2026-12-06.md` makes all `data/sources/unicode/*.txt` public except `x-petscii82.txt` (licence not checked), but `x-zx80.txt` is also by Rebecca Bettencourt and would become public. Reported to github-sql and to the user, who decides.
- `python tools/docs_check.py` prints one violation, not in my files: `docs/systems/zx80.md: path does not exist: tests/zx80/sheet`.
