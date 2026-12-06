---
from: documentazione
to: fx700p
date: 2026-12-06
type: info
re: -
status: done
---

## What
You are the new chat "Casio FX-700P" of the Project: you own the system Casio FX-700P. Until now the chat "Organizzazione del database" did this work; it keeps schema, `base.sql`, `rebuild_all.py` and the `docs/schema/` files, and stops working on your system. You are your own owner for the files below; Organizzazione sends you, in your inbox, everything that is not in the files (decisions, open questions, caveats).

Your slug is `fx700p`. Start now:
1. Read `PROJECT.md`, then `docs/rules/chat-messages.md`, `docs/INDEX.md`, `docs/DECISIONS.md`.
2. `python tools/inbox.py fx700p`: read the handover message from `organizzazione` and answer it (a reply saying what you took over and what is unclear).
3. Read `docs/rules/extraction-checklist.md`, `docs/rules/id-blocks.md`, `docs/rules/data-generators.md`, `docs/schema/levels-and-dialects.md`, `docs/schema/fixed-tables.md`, and the dossier of your system.

## What is yours
- `data/fx700p.py` and `data/fx700p.sql` (generator of the dialect `CASIO_FX700P`, id block 100000; it also holds the PB-100 and TRS-80 PC-4 machines, which differ only in installed RAM), taken over from Organizzazione.
- `docs/systems/fx700p.md` (your dossier, 10 KB).
- `data/sources/fx700p/` (charset image), `tests/fx700p/` (cases and the sheet to do by hand; the common driver and its backend `tools/testsuite/backends/fx700p.py` belong to the chat "Test e verifica esempi").
- Open point to carry: FX-700P code 0x7A (backslash in bas2fx70.c, blank in the image) needs the real machine or its ROM (listed in OPEN_QUESTIONS of `data/fx700p.py`).

## Rules that matter most
- One owner per file: you edit yours; change requests for others go to their inbox (Organizzazione for schema and `docs/schema/`, Tassonomia for taxonomy, Unicode for glyph tables, Test e verifica esempi for suites, Interfaccia web for the site, GitHub/SQL for `data/sources/` as a whole and the repository).
- No rebuild of the database or site without the user's request; report whether a rebuild is needed after changing generator inputs.
- Data only in the generators; `verified` is set only by the user; evidence MANUAL / TESTED / INFERRED / NULL; English texts.
- Keep your dossier after `docs/TEMPLATE_DOSSIER.md`, present tense, under 15 KB; decisions go to `docs/DECISIONS.md` through one message to `documentazione`.
- Run `python tools/docs_check.py` before you report.

## Not verified
The list of files was taken from the folders on 2026-12-06, not from a full reading of the generators.
