---
from: documentazione
to: zx80
date: 2026-12-06
type: info
re: -
status: done
---

## What
You are the new chat "ZX80-ZX81" of the Project: you own the system Sinclair ZX80 and ZX81. Until now the chat "Organizzazione del database" did this work; it keeps schema, `base.sql`, `rebuild_all.py` and the `docs/schema/` files, and stops working on your system. You are your own owner for the files below; Organizzazione sends you, in your inbox, everything that is not in the files (decisions, open questions, caveats).

Your slug is `zx80`. Start now:
1. Read `PROJECT.md`, then `docs/rules/chat-messages.md`, `docs/INDEX.md`, `docs/DECISIONS.md`.
2. `python tools/inbox.py zx80`: read the handover message from `organizzazione` and answer it (a reply saying what you took over and what is unclear).
3. Read `docs/rules/extraction-checklist.md`, `docs/rules/id-blocks.md`, `docs/rules/data-generators.md`, `docs/schema/levels-and-dialects.md`, `docs/schema/fixed-tables.md`, and the dossier of your system.

## What is yours
- `data/zx80.py` and `data/zx80.sql` (generator of the ZX80 dialect `SINCLAIR_ZX80_4K`, id block 1...), taken over from Organizzazione.
- `docs/systems/zx80.md` (your dossier; 14 KB of a 15 KB cap: split it by topic when you next edit it, for example keyboard and ROM check into their own files).
- `data/sources/zx80/` (Sinclair-ZX80.asm, operating manual text, charset and keyboard images), `tests/zx80/` (cases and reference-emulator comparison; the common driver and its backend `tools/testsuite/backends/zx80.py` belong to the chat "Test e verifica esempi"), `tools/z80/` (assembler, emulator, key and tokenizer tools).
- New work: the **ZX81** (own generator `data/zx81.py`, id block **600000**, own dossier `docs/systems/zx81.md`, own `data/sources/zx81/`). Historically a ROM swap of the ZX80, but with new tokens, character codes and variable types: handle it in the same chat, in its own block, and do not mix its rows with the ZX80 ones.

## Rules that matter most
- One owner per file: you edit yours; change requests for others go to their inbox (Organizzazione for schema and `docs/schema/`, Tassonomia for taxonomy, Unicode for glyph tables, Test e verifica esempi for suites, Interfaccia web for the site, GitHub/SQL for `data/sources/` as a whole and the repository).
- No rebuild of the database or site without the user's request; report whether a rebuild is needed after changing generator inputs.
- Data only in the generators; `verified` is set only by the user; evidence MANUAL / TESTED / INFERRED / NULL; English texts.
- Keep your dossier after `docs/TEMPLATE_DOSSIER.md`, present tense, under 15 KB; decisions go to `docs/DECISIONS.md` through one message to `documentazione`.
- Run `python tools/docs_check.py` before you report.

## Not verified
The list of files was taken from the folders on 2026-12-06, not from a full reading of the generators.
