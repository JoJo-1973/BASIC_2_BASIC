---
owner: chat "Documentazione"
scope: id blocks of the data generators (COMX-35 sub-blocks confirmed by the chat COMX against the code, 2026-12-06) (one block per dialect, COMX-35 sub-blocks, reserved blocks, load order); not the content of the generators
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Id blocks of the data generators

## Rule

- The generators write explicit ids, so each dialect uses its own block: the id of every row is the block offset (`ID = ...` at the top of the generator) plus the local id.
- The next new dialect takes the next free block.
- A layer of a dialect that extends another one uses a sub-block of the base dialect's block.
- The ranges of one table must not overlap between files, even inside one block.
- No dialect may use the block `900000+` (see below).

## Blocks

| Block | Dialect / generator | Notes |
|---|---|---|
| 1, 2, 3... | Sinclair ZX80 (`data/zx80.py`) | no offset; the tables example, feature, entry_error and error_rule use the explicit range 90001-99999 (D-0532) |
| 100000 | Casio FX-700P (`data/fx700p.py`) | `ID = 100000` is added to every id except those of the machine FX700P, its dialect and its layer, which are 2 (the other machines PB100 and TRS80_PC4 are 100002 and 100003) |
| 200000 | Dartmouth BASIC (`data/dartmouth.py`) | `ID = 200000` |
| 290000 | Teletype Model 33 ASR (`data/asr33.py`, shared by Dartmouth and Altair; loaded before the other data files) | `ID = 290000` |
| 300000 | Apple I BASIC (`data/apple1.py`) | `ID = 300000` |
| 400000 | Altair BASIC (`data/altair.py`) | `ID = 400000` |
| 500000 | COMX-35 (`data/comx35.py`) | `ID = 500000`; 500000-509999 is reserved for the core (machine, BASIC V1.00 core layer, dialect 500001, character codes; its real extent is not verified); sub-blocks below |
| 600000 | Sinclair ZX81 (generator data/zx81.py, to be written by the chat ZX80/ZX81) | `ID = 600000`; the ZX81 has its own block although it is handled with the ZX80 (new tokens, character codes and variable types; decision 2026-12-06) |
| 700000 | not used | block of the transitional conversion of the block structures, removed on 2026-12-13; do not reuse the numbers |
| 800000... | next dialects | one block each |
| 900000+ | lineage generator (`data/lineage.py`, `SOURCE_ID = 900000`) | the rows of `source` that it writes (lineage sources are 900001+); reserved, no dialect may use it |

## COMX-35 sub-blocks

The generator of each sub-block is in `data/`; ids are explicit unless stated.

| Sub-block | Content | Generator |
|---|---|---|
| 510000+ | COMX BASIC V1.04 (HSDC): dialect 510001, layer 510002, sources 510101-510102, entries 512000-512004, forms 512000+; syntax nodes from 6,600,001 (`(block + 150000) * 10`) | `comx35_070_v104.py` |
| 520000+ | hardware modules (11 modules in the COMX block: expansion box, cards, SUPERBOARD...), connections, layers | `comx35_100_modules.py` |
| 530000+ | firmware with its own ROM: firmware 530001 (thermal printer card) and 530002 (Superboard V1.2), commands 531000+, sources 530101-530102 | `comx35_040_firmware.py` |
| 540000+ | cards reached by CARD/CALL: CARD/CALL entries of the printer, serial, F&M, 80-column and USB V1.0 variants, firmware 540001-540005, sources 540101-540103, commands and accesses (`firmware_access` without a fixed id), and the Superboard V1.2 block | `comx35_110_cards.py` |
| 550000+ | shared by the DOS layer and the USB commands of the Superboard V1.2 (commands 551001-551112, source 550101); no id is used twice in the same table. Dialect `COMX-35 Superboard BASIC`: id 550001, layer 550002 (chat COMX, 2026-12-06). Id 550001 is both the DOS layer and the Superboard dialect: different tables, no conflict | `comx35_020_dos.py`, `comx35_120_usb.py` |
| 560000+ | 80-column board layer | `comx35_010_80col.py` |
| 570000+ | expansion box layer: family of dialects 570001, sources 570002 (manual) and 570003 (ROM) | `comx35_030_expbox.py` |
| 580000+ | printer card layer: sources 580002 and 580003 | `comx35_060_printer.py` |
| 590000+ | F&M BASIC V2.00: layer 590001 | `comx35_050_fm.py` |

- Ids of `syntax_node`, to avoid collisions between files: the generator of a block starts at `(block + 150000) * 10`, except `zzcards` and `zzusb`, which start at `(block + 300000) * 10` (6,900,000 was already used by `comx35_050_fm`).

## Load order

- The COMX-35 files load in alphabetical order: comx35, 80col, dos, expbox, firmware, fm, printer, v104, zmodules, zzcards, zzusb (confirm the position of v104 with the COMX chat).
- A source must exist before the rows that cite it: the firmware sheets of the printer cards are in `zzcards`, which loads after `printer`.

## Generated ids (D-0431)

A row of a table whose INSERT gives no id has an id that depends on the load order: in the full build the generated ids belong to other chats' rows. No generator refers to such a row by number from another statement or file (for example an UPDATE of examples by a generated id). Use explicit ids in your own block, or select by natural key (for example `entry_id`, `form_id`, `position`).

## See also

- `docs/rules/data-generators.md` (how the data files are written and rebuilt).
- `docs/schema/hardware-modules.md` (modules, dependencies, dialect families).
- History: the collision between lineage and COMX (both started at 500000, found on 2026-12-04) is a line of `docs/DECISIONS.md`.

## Block of the sources cited (D-0537)

The column `source_block` of `machine` and `dialect` names the block of the ids of the sources that the rows of the system cite, only when it differs from the block of its own ids (NULL = the block of the id). It replaces the map SOURCE_BLOCKS of `build_site.py` and `tools/refs.py`.
