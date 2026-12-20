# BASIC 2 BASIC: working rules

Encyclopedia of the BASIC dialects of the 8-bit computers of the 1980s. SQLite database (3.37+, `STRICT` tables) built from generators; Letos is **only for consulting** it. Working folder `C:\Users\stefa\Documents\BASIC_2_BASIC`, public repository `https://github.com/JoJo-1973/BASIC_2_BASIC`, site on GitHub Pages. All project texts are in English; replies to the user are in Italian.

This file is short on purpose (cap 15 KB). The knowledge is in `docs/`; `docs/INDEX.md` lists the `.md` files with owner and state (the source files and the archive are in `docs/INDEX_sources.md` and `docs/INDEX_archive.md`). The previous 230 KB `PROJECT.md` is kept in `docs/archive/PROJECT_frozen_2026-12-06.md` (md5 21888ad83e026787ff5d21613940f87a).

## Inviolable rules

1. **The disk is the only source of truth.** The documents of the claude.ai Project are not working files; do not read, write or copy files there unless the user asks. `PROJECT.md` lives only on disk.
2. **One owner per file.** Others read it and send change requests to the owner (owners: table below and `docs/INDEX.md`).
3. **Edit shared files with the protocol**: stage, note md5 and mtime, write `<file>.new` then `os.replace`, recheck the md5 before writing, commit with `expectedMtimeMs`, verify the md5 afterwards, never force.
4. **No rebuild without a request**: do not run `build_database.py`, `rebuild_all.py` or `build_site.py` unless the user asks. A chat that changes generator inputs reports whether a rebuild is needed.
5. **Nothing is deleted without the user's confirmation.** Absorbed request messages go to `docs/archive/`.
6. **Evidence and sources**: a fact is MANUAL (a source states it), TESTED (checked on a machine or emulator), INFERRED (deduced), or NULL (not assessed). What Claude writes starts unverified (`verified` = 0). Where a source does not state a fact, leave it "da verificare": never guess. Gemini-generated material is not a source. Only facts checked against sources actually read count.
7. **Data are edited only in the generators** (`data/*.py`, `schema.sql`, `data/base.sql`), never by hand in Letos: a change made there is lost at the next rebuild.
8. **Every entry has an action, at least one example, and every glyph a Unicode status** before its dialect is closed (`docs/schema/syntax-forms-types-tree.md`, `docs/schema/unicode.md`, `docs/rules/extraction-checklist.md`).
9. **Texts and identifiers in English**, including file names, scripts, the site and documentation.
10. **Taxonomy**: only the chat "Tassonomia" edits `taxonomy/` and the lineage CSV files (`data/sources/lineage/`); the tree holds only ancestry, everything else goes to the relations file. Perimeter: all dialects of the genealogy except TI-BASIC calculators, COMAL, Dartmouth ancestors and HP RPN calculators (excluded by decision). Inclusion: only versions showing a real evolution of the dialect (user decision 2026-11-28).

## Who owns what (proposed; confirmed in `docs/INDEX.md`)

| Owner (chat) | Files and folders |
|---|---|
| Documentazione | `PROJECT.md`, `docs/` (except the dossiers below), `tools/docs_*.py` |
| Organizzazione del database | `schema.sql`, `data/base.sql`, `build_database.py`, `rebuild_all.py`, `docs/schema/` |
| ZX80-ZX81 | `data/zx80.py`, data/zx81.py (to be written, id block 600000), `data/sources/zx80/`, `tests/zx80/`, `tools/z80/`, `docs/systems/zx80.md`, docs/systems/zx81.md (to be written) |
| Casio FX-700P | `data/fx700p.py`, `data/sources/fx700p/`, `tests/fx700p/`, `docs/systems/fx700p.md`, `docs/systems/fx700p-codes-and-memory.md` |
| Interfaccia web | `build_site.py`, `templates/`, `static/`, `render_syntax.py`, `docs/STYLE_SITE.md`, `tests/site_rules.py` |
| Tassonomia | `taxonomy/`, `data/sources/lineage/*.csv`, `data/lineage.py` |
| Dartmouth | `data/dartmouth.py`, `data/sources/dartmouth/`, dossier `docs/systems/dartmouth*.md` |
| Disassemblatore GE-235 | `tools/gecos/`, `tests/dartmouth/emulator/`, dossier `docs/systems/ge235*.md` (`tests/dartmouth/EMULATOR_COMPARE.md` is kept by Test) |
| COMX-35 | `data/comx35*.py`, `data/sources/comx35/`, `docs/systems/comx35.md` |
| Apple I, Altair | `data/apple1.py`, `data/altair.py`, their `data/sources/` folders and dossiers |
| GitHub/SQL | `data/sources/` as a whole (what is kept, what is public), `.gitignore`, `.gitattributes`, repository and GitHub Pages; each system chat keeps writing its own subfolder |
| Unicode | `tools/unicode/`, `data/sources/unicode/`, `docs/schema/unicode.md` |
| Test e verifica esempi | `tests/` (`tests/PROCEDURE.md`), `docs/rules/test-suites.md` |

## Load order for a chat

1. This file. 2. `docs/INDEX.md` (find the files of your topic). 3. `docs/DECISIONS.md` (the newest decisions and the list of the decision files by topic; read also the file of your topic in `docs/decisions/`; newest wins). 4. The files in the table below. 5. Your system dossier in `docs/systems/`, if you work on a system. 6. Your inbox: `python tools/inbox.py <slug>` (slugs in `docs/rules/chat-messages.md`); read open messages before you start, and again before you report; `python tools/inbox.py <slug>` reads and checks, `python tools/inbox.py <slug> --close` closes what you have read.

## If you work on X, read Y

| Task | Read |
|---|---|
| A new dialect or machine | `docs/rules/extraction-checklist.md`, `docs/rules/id-blocks.md`, `docs/rules/data-generators.md`, `docs/schema/levels-and-dialects.md`, `docs/schema/fixed-tables.md` |
| Entries, syntax, actions, examples | `docs/schema/syntax-forms-types-tree.md`, `docs/schema/parameter-types-and-returns.md`, `docs/schema/action-rules-and-special-entries.md`, `docs/rules/types-filling-order.md`, `docs/schema/features-and-examples.md`, `docs/schema/lexicon-and-syntax.md`, `docs/schema/operators-keywords-notation.md` |
| Entry usage, implemented flag | `docs/schema/entry-usage-and-implementation.md` |
| Keyboard, control codes, glyphs, Unicode, colours | `docs/schema/keyboard-codes.md`, `control-codes.md`, `character-sets-and-glyphs.md`, `unicode.md`, `colour-and-palettes.md` |
| Variables and types | `docs/schema/variable-types-and-base-marks.md` |
| Loops, subroutines | `docs/schema/control-structures.md` |
| Firmware, monitors, procedures | `docs/schema/firmware.md`, `docs/schema/hardware-modules.md` |
| Machine data (video, colours, palettes, notes) | `docs/schema/machine-page.md` |
| Genealogy | `docs/schema/lineage.md`, `taxonomy/`, `data/sources/lineage/README.md` |
| The site | `docs/site/`, `docs/STYLE_SITE.md` |
| Tests | `docs/rules/test-suites.md`, `tests/PROCEDURE.md` |
| Files and folders | `docs/rules/files.md`, `docs/rules/shared-files.md` |
| Messages to or from another chat | `docs/rules/chat-messages.md`, `python tools/inbox.py` |
| A system | `docs/systems/<system>.md` (ZX80 and ZX81, FX-700P, Dartmouth and GE-235, Apple I, Altair, COMX-35) |
| Queries on the database | `docs/schema/typical-queries.md` |
| Decisions of a topic | `docs/decisions/process.md`, `schema.md`, `site.md`, `systems.md`, `taxonomy.md`, `tests.md` |
| Open questions | `docs/OPEN_QUESTIONS.md` and the dossier of the system |

## Id blocks (details in `docs/rules/id-blocks.md`)

ZX80 from 1; FX-700P 100000; Dartmouth 200000; Apple I 300000; Altair 400000; COMX-35 500000 (sub-blocks 520000-590000; 500000-509999 reserved for the core, 510000 V1.04); ZX81 600000; lineage and its sources 900001+ (assigned by `data/lineage.py` in file order). A chat uses only its own block.

## Reporting to the documentation chat

New decisions and knowledge go to your own dossier or file and are reported to "Documentazione" in one message with: what changed, which files, the md5 of the changed files, decisions to log (date, summary). Documentazione records decisions in `docs/DECISIONS.md` and keeps the index. Chats do not create new `.md` files for replies: a reply goes in the dossier or, to another chat, as a message file in its inbox `docs/_inbox/<slug>/` (format and life cycle: `docs/rules/chat-messages.md`).

`python tools/docs_check.py` checks the documentation (every `.md` in the index, front matter, size caps, broken paths and links, `DECISIONS.md` format); run it before reporting and fix the violations that concern your files. It prints only violations.
