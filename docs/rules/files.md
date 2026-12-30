---
owner: chat "Documentazione"
scope: map of the files and folders of the project root, data/, data/sources/ and tools/, and the build commands; checked against the disk and the database on 2026-12-06
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Files and folders

The list of the `.md` files is `docs/INDEX.md`. How files are shared and edited: `docs/rules/shared-files.md`. Id blocks: `docs/rules/id-blocks.md`.

## Root

| File | Contents |
|---|---|
| `schema.sql` | Tables, constraints, triggers and views (the facts of the schema are in its comments) |
| `test_data.sql` | Test data to exercise the schema (Commodore, Spectrum, GW-BASIC); loaded only with `--test` |
| `build_database.py` | Rebuilds `basic2basic.db`: schema + `data/base.sql` + all the other `data/*.sql`, `data/lineage.sql` last because it refers to the dialects (the part of a data script after the line `-- AFTER_LINEAGE` runs after it: see `docs/rules/data-generators.md`) (`--empty`: schema and base only; `--test`: test data). Empties the file instead of deleting it; the sqlite3 program is not needed. Disconnect the database in Letos before running it |
| `render_syntax.py` | Rebuilds the syntax of the entries from their syntax trees (also used as a module by the site generator) |
| `basic2basic.db` | Database built from the schema, the base data and the dialects in `data/` |
| `build_site.py` | Builds the static site in `site/` (templates in `templates/`, CSS and JS in `static/`) |
| `rebuild_all.py` | Rebuilds everything from scratch: runs every `data/*.py`, then `build_database.py`, then `build_site.py`, stopping at the first error (`--no-site`: data and database only). Disconnect the database in Letos before running it |
| `.gitignore`, `.gitattributes` | Git settings (see `docs/rules/project-rules.md`, Repository) |
| `README.md`, `.nojekyll` | Presentation of the repository; GitHub Pages setting |
| `_to_delete/<slug>/` | temporary files and folders of each chat (scratch outputs, test dumps, screenshots, `__pycache__`, `*.tmp`, emulator logs, intermediate and superseded copies); ignored by git; chats never delete, the user empties it; nothing that another chat or a generator reads, and no source, result or documentation, belongs there (D-0468) |
| `PROJECT.md` | Project rules (being replaced by a thin version, see `docs/DECISIONS.md`) |
| `TODO.txt` | Not described in PROJECT.md (owner to describe) |

Folders of the root: `data/`, `tools/`, `tests/`, `taxonomy/` (owner: chat Tassonomia), `docs/`, `templates/`, `static/`, `site/` (generated), `_preview/`, and `charsets/` (generated fonts, documentation sheets and code mappings, one subfolder per character set, owner chat Unicode; public: only the project's own work, third-party material stays in `data/sources/`).

## `data/`

Generated `.sql` files are not edited by hand. The load order of the COMX-35 files is in `docs/rules/id-blocks.md`.

| File | Contents |
|---|---|
| `data/base.sql` | Shared vocabularies: type classes, categories, operator classes, table kinds, action groups, actions, the feature catalogue, the standard ASCII control names |
| `data/zx80.py` / `.sql` | Sinclair ZX80 BASIC (4K): dialect `SINCLAIR_ZX80_4K` (chat ZX80-ZX81; the ZX81 will have its own data/zx81.py, id block 600000) |
| `data/fx700p.py` / `.sql` | Casio FX-700P BASIC: dialect `CASIO_FX700P` (chat Casio FX-700P) |
| `data/dartmouth.py` / `.sql` | Dartmouth BASIC, editions 1-4 and Card BASIC (five layers, five dialects) |
| `data/apple1.py` / `.sql` | Apple I BASIC (four layers, four dialects: C, D, Huston, Nelson's patch) |
| `data/altair.py` / `.sql` | Altair BASIC: dialects `ALTAIR_BASIC_1_0` and `ALTAIR_BASIC_2_0_8K` |
| `data/comx35.py` / `.sql` | COMX-35 BASIC V1.00: core layer `COMX35_V100_core` (id 500001), dialect `COMX35_BASIC_V100` (500001), machine COMX-35, its character sets |
| `data/comx35_020_dos.py` / `.sql` | DOS layer `COMX35_DOS_layer` (id 550001); no dialect of its own. Depends on `comx35.sql` |
| `data/comx35_010_80col.py` / `.sql` | 80-column board layer `COMX35_80COL_layer` (id 560001); no dialect of its own. Depends on `comx35.sql`: it has `character_code` REPLACE rows that point at ids 504000 + code of the base layer |
| `data/comx35_030_expbox.py` / `.sql` | Expansion box layer `COMX35_EXPBOX_layer` (id 570001) and the family dialect `COMX35_BASIC_V100_EXPBOX` (id 570001). Depends on `comx35.sql` |
| `data/comx35_060_printer.py` / `.sql` | Printer card layer `COMX35_PRINTER_layer` (id 580001); no dialect of its own. Depends on `comx35.sql` |
| `data/comx35_050_fm.py` / `.sql` | F&M BASIC V2.00: layer `COMX35_FM_V200_layer` and dialect `COMX35_FM_BASIC_V200` (both id 590001). Depends on `comx35.sql` |
| `data/comx35_100_modules.py` / `.sql` | COMX-35 hardware modules, connections, layers |
| `data/comx35_040_firmware.py` / `.sql` | Firmware with its own ROM (thermal printer card, Superboard V1.2) and its commands |
| `data/comx35_110_cards.py` / `.sql` | Cards reached by CARD/CALL: firmware, sources, commands and accesses |
| `data/comx35_120_usb.py` / `.sql` | Superboard V1.2: dialect `COMX35_SUPERBOARD_BASIC` (id 550001), layer `COMX35_SUPERBOARD_layer` (id 550002), USB commands |
| `data/lineage.py` / `.sql` | Lineage (genealogy of all BASIC dialects, see `docs/schema/lineage.md`): reads `data/sources/lineage/*.csv` |

## `data/sources/` (one subfolder per system)

- Subfolders: `zx80/`, `apple1/`, `dartmouth/`, `fx700p/`, `altair/`, `comx35/`, `lineage/`, `unicode/`.
- `lineage/`: exports of the taxonomy chat (CSV files, `;`, UTF-8): owned by that chat, read-only for the others. `data/lineage.py` reads it; `comx35/` (CSV) and `unicode/` (UCD files, `x-*.txt`, `pua-b2b.txt`) are also read by generators.
- `unicode/`: Unicode Character Database files (18.0.0), the documents of the Unicode proposals for legacy computers and the mapping tables glyph code -> code point (`x-<set>.txt`, format of Rebecca Bettencourt): owned by the chat Unicode.
- `comx35/`: the COMX-35 analyses and tables, owned by the chat COMX-35.
- `fx700p/`: manuals, saved web pages, `bas2fx70/` and `casutil/`, owned by the chat Casio FX-700P. `apple1/images/`: the Apple I ROM images (local, third-party).
- What is public and what stays local, folder by folder: `data/sources/README.md` (owner: chat GitHub/SQL; whitelist in `.gitignore`).
- Other contents (not exhaustive; the images are local only, removed from the public history by D-0469): `zx80/zx80_charset.png` (image of the character set); `zx80/zx80_keyboard.png` (keyboard legends drawn by Grant Searle); `fx700p/fx700p_charset.png` (the 128 FX-700P glyphs, 5x7 pixels in a 16x8 grid); `dartmouth/basicmanual_1964.pdf` (Dartmouth BASIC manual of May 1964, Part I); `dartmouth/BASIC_4th_Edition_Jan68.pdf` (Dartmouth BASIC 4th edition); `dartmouth/196410_BASIC.pdf` (Dartmouth BASIC of 1 October 1964: 2nd edition and Card BASIC); `dartmouth/Kurtz.pdf` (T. E. Kurtz, "BASIC", HOPL I, 1981); `dartmouth/teletype.ttf` (the font "TeleType ASR 33 UK", (c) 2015 David Bonham, from which the Dartmouth glyphs are rasterized).

## `tools/`

Outside `data/` because `rebuild_all.py` runs every `data/*.py`.

| Folder / file | Contents | Owner |
|---|---|---|
| `tools/music_table.py` | table of the best approximations of the equal temperament (A4 = 440 Hz) from `musical_note_rule`, and check of the stored rows; owner Organizzazione |
| `tools/verify.py`, `data/verified.csv` | applies at build the rows verified by the user (`add TABLE KEY...`, `list`, `check`); stale rows reported, not applied; owner Organizzazione (D-0528) |
| `tools/ceiling.py` | creates at build the views of the ceiling of the evidence (`v_fact_ceiling`, `v_above_ceiling`, per dialect `v_fact_ceiling_dialect`, `v_above_ceiling_dialect`); owner Organizzazione (`docs/schema/evidence-ceiling.md`) |
| `progress.py`, `history/progress_history.csv` | counts of the Progress page (rule A75) and the snapshot appended at every build of the real database (flag `--no-snapshot`); owner Interfaccia |
| `tools/gap_by_owner.py`, `tools/tested_check.py` | rows of `v_fact_source_gap` by owner; monitor of the evidence TESTED and verified (nothing TESTED for machines without a reference emulator); owner Organizzazione |
| `tools/sources_check.py` | read-only check of the register `source` (no title, kind NULL, WEB with no url, sources no row points to); owner Organizzazione |
| `tools/unicode/` | `unicode_tables.py` (names and tables, read by the generators), `x_tables.py`, `pua_registry.py`, `classify_<machine>.py` (classification of the glyphs) | chat Unicode |
| `tools/z80/` | `asm_z80.py`, `emu_z80.py`, `zx80_keys.py`, `zx80_inkey.asm`, `zx80_runner.py`, `zx80_tokenize.py`, `README_Z80_tools.md` (see `docs/systems/zx80.md`) | chat ZX80-ZX81 |
| `tools/6502/`, `tools/8080/`, `tools/1802/` | emulators and assemblers for the CPU, until they move into the framework (README in the folder where present) | system chats |
| `tools/emulators/` | shared CPU/device emulator framework (`core/`, `cpu/`, `devices/`, `machines/`; dossier `docs/systems/emulators.md`); `tools/emulators/external/` holds the third-party emulators and test binaries installed by the user and is never in the repository; the internal emulators in `tools/1802`, `tools/z80`, `tools/6502`, `tools/8080` stay with their owners until their retrofit (the GE-235 emulator already moved to `tools/emulators/ge235/`) | chat Emulatori |
| `tools/gecos/` | GE-235 disassembler, tables and checks (`README_GE235_tools.md`) and thin shims with the old emulator names; the GE-235 emulator is in `tools/emulators/ge235/` (D-0396) | chat Disassemblatore GE-235 |
| `tools/dartmouth/` | `make_tests.py`, `tests/` | chat Dartmouth / test chat |
| `tools/testsuite/` | `suite.py` (common driver), `backends/<dialect>.py` (one per emulator): see `docs/rules/test-suites.md` | chat "Test e verifica esempi" |
| `tools/site/` | `make_favicon.py` | chat Interfaccia web |
| `tools/docs_manuals.py` | generates `data/sources/MANUALS.md`, the local inventory of manuals and datasheets (never published) | chat Documentazione |
| `tools/docs_inventory.py`, `tools/docs_split.py` | documentation reorganization (phases 0 and 2) | chat Documentazione |

## Commands

```
python rebuild_all.py            (= the steps below, plus every data/*.py)
python data/zx80.py
python build_database.py
python render_syntax.py basic2basic.db --dialect SINCLAIR_ZX80_4K
python render_syntax.py basic2basic.db --entry PRINT
python build_site.py
```

## Dossier files of the ZX80

`docs/systems/zx80.md` (main), `zx80-codes-and-memory.md`, `zx80-rom-check.md`, `zx80-keyboard.md`: owner chat ZX80-ZX81.
