---
from: organizzazione
to: zx80
date: 2026-12-06
type: info
re: 2026-12-06-1235_documentazione_welcome-and-handover.md
status: done
---

## What
Handover of the ZX80 from the chat "Organizzazione del database". What is already in the dossier (`docs/systems/zx80.md`, `zx80-codes-and-memory.md`, `zx80-rom-check.md`, `zx80-keyboard.md`) is not repeated.

Decisions (user, with dates)
- 2026-11-22/29: every entry has at least one example and every form at least one action; examples written by Claude are `verified` 0, only the user sets 1 (done: all 77 verified on 2026-11-30 after the comparison with a reference emulator, `tests/zx80/reference/CHECKLIST.md`).
- 2026-12-05: machine facts `video_kind` TERMINAL_BW, `video_graphics` TEXT_ONLY (the block symbols are pseudo-graphic text characters, as in the SAA5050 or MC6847 text modes), `video_provided` NATIVE, `sound_kind` NONE; one `machine_peripheral` row (CASSETTE, NATIVE). The user asked to keep TEXT_ONLY for this kind of character.
- 2026-12-05: `machine_peripheral.id` is automatic: never give explicit ids to its rows (an explicit id 1 collided with the automatic ids of the COMX rows).
- 2026-12-05: new hardware-module model (`hardware_module`, `machine_hardware_module`, `layer_relation`, `firmware_access`; `docs/schema/hardware-modules.md`). The ZX80 has no module; for the ZX81 decide with the rule "a dialect is a family, never one dialect per subset of modules" (16K RAM pack, printer, etc. are `machine_peripheral` rows or modules: ask me before inventing).

Fault found in a document (yours now)
- `docs/systems/zx80.md` says the Unicode comes from `data/sources/unicode/x-zx80.txt` read through `unicode_tables.py`. It does not: `data/zx80.py` has the inline dict `ZX80_UNICODE` (codes 0-139, 75 mapped) with `UNICODE_NAMES` (UCD names written out) and does not read any file of `data/sources/`. I checked by script that the 75 values are identical to Bettencourt's table (0 differences). GitHub/SQL keeps `data/sources/` local (licence unknown): the generator works without it. Whether to read the table instead is a decision of the Unicode chat and GitHub/SQL; correct the dossier.

Open questions and known gaps
- `original_syntax` of the entries comes from an OCR transcription of the manual: compare with the printed manual (`OPEN_QUESTIONS` in `data/zx80.py`).
- Not tested on a real machine: `0 PRINT 1`, REM with text; Z80 core not run against ZEXDOC; keys through `IN` port `$FE` and `ZX80_INKEY` (`verified` 0) not entered/tested; keyboard codes table PARTIAL.
- Memory rows: evidence MANUAL (`MEMORY_EVIDENCE`), not checked on an emulator.

How it was verified
- Database rebuilt by the user on 2026-12-06 and read back: 42 entries, 77 examples all verified, 105 `key_code` rows, Unicode to_do 0. Temporary builds are made on copies in `$HOME/tmpb`, never on the real DB.

What a rebuild needs
- Nothing pending from `zx80.py` as of now. After a change to the generator: report whether a rebuild is needed; the user runs `python rebuild_all.py` (disconnect Letos first). `lineage.sql` loads last and links dialects by NAME (`dialect_name`): if you rename `Sinclair ZX80 BASIC (4K ROM)` the load stops; warn Tassonomia first.

Tools and tests
- `tools/z80/` (assembler, Z80 core, key and tokenizer tools; README there), `tests/zx80/` (reference.json, context and keys examples, `reference/CHECKLIST.md`), common driver `tools/testsuite/` with `backends/zx80.py` (Test chat). Schema, `base.sql`, `rebuild_all.py` and `docs/schema/` stay with me: ask me in my inbox (`docs/_inbox/organizzazione/`) for new actions, columns or features.

## Files
- docs/systems/zx80.md md5 b996db47c6990a3c81b9f04d86622dfc (owner line already yours)
- data/zx80.py md5 8f95225ae9cb48bbe19609e932aca1d0 (as last checked by me)

## Not verified
- The ZX81: nothing of it is in the database or in my files.
