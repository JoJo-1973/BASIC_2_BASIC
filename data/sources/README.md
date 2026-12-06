# data/sources

Source material of BASIC 2 BASIC: manuals, listings, images, emulator logs, and the analyses and tables the project writes from them. One subfolder per system (`altair/`, `apple1/`, `comx35/`, `dartmouth/`, `fx700p/`, `zx80/`), plus `lineage/` (genealogy) and `unicode/` (Unicode data and mapping tables).

## What is public and what stays local

The repository is public, but most of this folder is not. **Third-party material stays on the editor's disk** and is not distributed: manuals and their page scans, ROM images, listings and disassemblies, tape images, fonts, programs, web pages and images made by others. It is cited, not copied: the title, author, publisher, year and address of each source are in the `source` table of the database (`basic2basic.db`) and in the dossier of the system (`docs/systems/`).

**Public** are only two kinds of files:

1. the files the generators read, so that a clone of the repository can rebuild the database:
   - `lineage/*.csv` (read by `data/lineage.py`);
   - `comx35/*.csv` (read by `data/comx35.py` and `data/comx35_zzusb.py`);
   - `unicode/UnicodeData.txt`, `ReadMe.txt`, `pua-b2b.txt` and the mapping tables `x-*.txt` written by the project (read by `tools/unicode/unicode_tables.py` and `pua_registry.py`);
2. the project's own work: analyses (`.md`), tables (`.csv`), test programs (`.bas`) and their key files, test results, emulator logs and screenshots.

The rule is written as a whitelist in the root `.gitignore`. A new file in a subfolder stays local unless its name matches a line there; to publish a file a generator needs, or an analysis with another extension, ask the chat "GitHub/SQL". Public analyses do not copy long passages of manuals.

| Folder | Public | Local only |
|---|---|---|
| `altair/` | the two memory maps `*_memory_map.md` | manuals, tape images (`.tap`) and their notes, disassembly listings (`.lst`) |
| `apple1/` | nothing | manuals, disassemblies (`.asm`, `.s`), ROM listing, images, the MM5740 keyboard table, the ROM images in `images/` |
| `comx35/` | analyses `*.md`, tables `*.csv`, test programs `*.bas` and `*_keyfile.txt`, emulator screenshots `ctone_*.png` | manuals (PDF; two of them are over the 100 MB limit of GitHub), page scans in `_pagine/` |
| `dartmouth/` | `D30_vs_DTSSWin.md`, the DTSS-Win logs `DTSS-Win_LOG_*.txt` | manuals, listings `BA-1.txt` to `BA-3.txt` and `D-30 Exec.txt`, `BASICCOMPILER.TRU`, `DTSS.EXE`, `teletype.ttf`, images |
| `fx700p/` | nothing | manuals, saved web pages, `bas2fx70/`, `casutil/`, `basic-compare.ods`, `fx700p_charset.png` |
| `lineage/` | everything | nothing |
| `unicode/` | the UCD text files, `pua-b2b.txt`, the project's tables `x-fx700p.txt`, `x-comx35-40col.txt`, `x-comx35-80col-v1.0.txt`, `x-comx35-80col-v1.1.txt` | the proposal documents (`*-terminals-*.pdf`), `x-zx80.txt` and `x-petscii82.txt` (see below) |
| `zx80/` | nothing | manual, ROM disassembly, character set and keyboard images |

## Third-party files that a clone may want

- `unicode/x-zx80.txt` and `unicode/x-petscii82.txt` are mapping tables by Rebecca Bettencourt, from https://kreativekorp.com/charset, which states no licence for them; they stay local until their licence is known. No generator needs them: the ZX80 code points are written inline in `data/zx80.py`.
- Some tools read local files and do not run from a clone: `tools/gecos/numfmt.py` (`dartmouth/BASICCOMPILER.TRU`), `tools/6502/apple1_images.py` (the Apple I listings in `apple1/`).

## Unicode Character Database

The files `Blocks.txt`, `NameAliases.txt`, `NamesList.txt`, `ReadMe.txt`, `StandardizedVariants.txt` and `UnicodeData.txt` in `unicode/` are the Unicode Character Database, version 18.0.0, copied unchanged.

Copyright © 2026 Unicode®, Inc. Unicode and the Unicode Logo are registered trademarks of Unicode, Inc. in the U.S. and other countries. Distributed under the Unicode License v3; terms of use and license: https://www.unicode.org/terms_of_use.html and https://www.unicode.org/license.txt.
