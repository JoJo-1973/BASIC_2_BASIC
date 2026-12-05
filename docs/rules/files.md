---
owner: chat "Documentazione" (provisional; owner chat to be confirmed at migration)
scope: Files: shared-file protocol and file conventions; text moved verbatim from PROJECT.md, not yet consolidated
status: draft
last_review: 2026-12-06
cap: 15 KB
generated_by: docs_split.py
---

# Files: shared-file protocol and file conventions

<!-- moved verbatim from PROJECT.md (md5 21888ad83e026787ff5d21613940f87a), paragraph ids 14,15,16; phase 3 consolidates -->

## Files

| File | Contents |
|---|---|
| `schema.sql` | Tables, constraints, triggers and views |
| `data/base.sql` | Shared vocabularies: type classes, categories, operator classes, table kinds, action groups, actions |
| `data/zx80.py` | Data source for Sinclair ZX80 BASIC (4K ROM); generates `data/zx80.sql` |
| `data/zx80.sql` | ZX80 data (generated: do not edit by hand) |
| `data/fx700p.py` | Data source for Casio FX-700P BASIC; generates `data/fx700p.sql` (generated: do not edit by hand) |
| `data/dartmouth.py` | Data source for Dartmouth BASIC, editions 1-4 and Card BASIC (five layers, five dialects); generates `data/dartmouth.sql` (generated: do not edit by hand) |
| `data/apple1.py` | Data source for Apple I BASIC (four layers, four dialects: C, D, Huston, Nelson's patch); generates `data/apple1.sql` (generated: do not edit by hand) |
| `data/altair.py` | Data source for Altair BASIC (for now one layer and one dialect: 1.0); generates `data/altair.sql` (generated: do not edit by hand) |
| `data/comx35.py` | Data source for COMX-35 BASIC V1.00 (core layer, machine COMX-35, five character sets); generates `data/comx35.sql` (generated: do not edit by hand) |
| `data/comx35_dos.py` | Data source for the DOS layer of the COMX-35 (layer `COMX35_DOS_layer` id 550001, dialect `COMX35_BASIC_V100_DOS` id 550001); generates `data/comx35_dos.sql` (generated). Depends on `comx35.sql` |
| `data/comx35_80col.py` | Data source for the 80-column board layer of the COMX-35 (layer `COMX35_80COL_layer` id 560001, dialect `COMX35_BASIC_V100_80COL` id 560001); generates `data/comx35_80col.sql` (generated). Depends on `comx35.sql`: it has `character_code` REPLACE rows that point at ids 504000 + code of the base layer. Load order (alphabetical): `comx35.sql`, `comx35_80col.sql`, `comx35_dos.sql` |
| `data/comx35_expbox.py` | Data source for the expansion box layer of the COMX-35 (layer `COMX35_EXPBOX_layer` id 570001, dialect `COMX35_BASIC_V100_EXPBOX`); generates `data/comx35_expbox.sql` (generated). Depends on `comx35.sql`; load order (alphabetical): `comx35.sql`, `comx35_80col.sql`, `comx35_dos.sql`, `comx35_expbox.sql`, `comx35_fm.sql`, `comx35_printer.sql` |
| `data/comx35_printer.py` | Data source for the printer card layer of the COMX-35 (layer id 580001); generates `data/comx35_printer.sql` (generated). Depends on `comx35.sql` |
| `data/comx35_fm.py` | Data source for F&M BASIC V2.00 on the COMX-35 (layer id 590001, dialect `COMX35_FM_BASIC_V200`); generates `data/comx35_fm.sql` (generated). Depends on `comx35.sql` |
| `data/lineage.py` | Data source for the lineage (genealogy of all BASIC dialects, see "Lineage"); reads `data/sources/lineage/*.csv` and generates `data/lineage.sql` (generated: do not edit by hand) |
| `data/sources/unicode/` | Unicode Character Database files (18.0.0), the documents of the Unicode proposals for legacy computers and the mapping tables glyph code -> code point (`x-<set>.txt`, format of Rebecca Bettencourt): owned by the chat Unicode (see "Unicode for every glyph") |
| `tools/unicode/` | `unicode_tables.py` (names and tables, read by the generators), `x_tables.py`, `classify_<machine>.py` (classification of the glyphs): chat Unicode. Outside `data/` because `rebuild_all.py` runs every `data/*.py` |
| `data/sources/lineage/` | Exports of the taxonomy chat (10 CSV files, `;`, UTF-8): owned by that chat, read-only for the others |
| `data/sources/` | Source material, **one subfolder per system** (reorganized by the editor, 2026-11-29): `zx80/`, `apple1/`, `dartmouth/`, `fx700p/`, `altair/`, `lineage/`; the paths in the generators' source texts and in the docs were updated the same day (the only file the generators read is `lineage/`, whose path did not change; `teletype.ttf`, deleted by mistake, was restored in `dartmouth/`). Contents (`zx80_charset.png`, image of the character set; `zx80_keyboard.png`, keyboard legends drawn by Grant Searle; `fx700p_charset.png`, the 128 FX-700P glyphs, 5x7 pixels in a 16x8 grid; `basicmanual_1964.pdf`, Dartmouth BASIC manual of May 1964, Part I; `BASIC_4th_Edition_Jan68.pdf`, Dartmouth BASIC 4th edition; `196410_BASIC.pdf`, Dartmouth BASIC of 1 October 1964 (2nd edition and Card BASIC); `Kurtz.pdf`, T. E. Kurtz, "BASIC", HOPL I (1981); `teletype.ttf`, the font "TeleType ASR 33 UK" (© 2015 David Bonham) from which the Dartmouth glyphs are rasterized) |
| `test_data.sql` | Test data to exercise the schema (Commodore, Spectrum, GW-BASIC); loaded only with `--test` |
| `build_database.py` | Rebuilds `basic2basic.db`: schema + `data/base.sql` + all the other `data/*.sql`, `data/lineage.sql` last because it refers to the dialects (`--empty`: schema and base only; `--test`: test data). Empties the file instead of deleting it; the sqlite3 program is not needed. Disconnect the database in Letos before running it |
| `render_syntax.py` | Rebuilds the syntax of the entries from their syntax trees |
| `basic2basic.db` | Database built from the schema, the base data and the dialects in `data/` |
| `build_site.py` | Builds the static site in `site/` (templates in `templates/`, CSS and JS in `static/`) |
| `rebuild_all.py` | Rebuilds everything from scratch: runs every `data/*.py`, then `build_database.py`, then `build_site.py`, stopping at the first error (`--no-site`: data and database only). Disconnect the database in Letos before running it |
| `.gitignore`, `.gitattributes` | Git settings (see "Repository") |
| `README.md`, `.nojekyll` | Presentation of the repository; GitHub Pages setting (see "Repository") |

```
python rebuild_all.py            (= the three steps below)
python data/zx80.py
python build_database.py
python render_syntax.py basic2basic.db --dialect SINCLAIR_ZX80_4K
python render_syntax.py basic2basic.db --entry PRINT
python build_site.py
```
