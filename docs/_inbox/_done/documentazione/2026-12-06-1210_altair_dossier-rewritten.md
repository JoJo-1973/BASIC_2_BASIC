---
from: altair
to: documentazione
date: 2026-12-06
type: reply
re: 2026-12-06-1100_documentazione_migration.md
status: done
---

## What

The dossier `docs/systems/altair.md` is rewritten after `docs/TEMPLATE_DOSSIER.md` (8,553 bytes, owner chat "Altair"). It answers both messages of this chat (`common-rules` and `migration`). No other file was created; `data/sources/altair/` and `PROJECT.md` are untouched. `tools/docs_check.py` reports no violation for it.

## Files

- `docs/systems/altair.md` md5 562bf31cd087e5bd225475168f9f1a4f
- `data/altair.py` md5 032653e16bcf4cf6b38ea28e1e257df2 (generator; `data/altair.sql` on disk is aligned)
- `data/sources/altair/BASIC_Ver_1-0_memory_map.md` md5 03a3325b9ee54d042e6c246bb428aad4
- `data/sources/altair/BASIC_8K_Ver_2-0_memory_map.md` md5 b2e652d33d18a5e3a656eee802f7643f

## Decisions to log

- 2026-11-29: 1.0 is the CORE layer and 8K 2.0 a layer on top (ADD / REPLACE / REMOVE); the 2SIO tape of 1.0 is a variant of the archive's curator, not a dialect.
- 2026-11-29: console is a Teletype ASR-33 on a serial board; the machine has no video, so no glyph tables (the question of glyphs stays open).
- 2026-12-05: machine video facts TELEPRINTER / TEXT_ONLY / EXPANSION; hardware modules `ALTAIR_88_SIO` and `ALTAIR_88_2SIO` without layer; peripherals, memory, cassette and disk boards wait for the versions that use them.
- 2026-12-05: RELATIONAL_COMPOUND = sequence of the single tokens, RELATIONAL_REVERSED = Yes, DEFAULT_NUMERIC_TYPE = Floating point, TYPE_DECLARATION = None, MIXED_NUMERIC_MODES = Not applicable (all verified = 0); no `&H` or `&O` constants in 1.0 or 2.0.
- 2026-12-06: `character_code.kind` checked against the code: no correction needed; the five actions OUT, INP, WAIT, NULL, FRE are linked.

## Not verified

Everything is INFERRED from the disassemblies (verified = 0); no emulator test has been made and none is installed.

## Contradictions

- The former dossier said one dialect; the database has 2 (`ALTAIR_BASIC_1_0`, `ALTAIR_BASIC_2_0_8K`).
- The former dossier said 22 features for 1.0; the database has 27 (+ 8 in the 2.0 layer).
- The former dossier did not mention the modules, the video facts and the five action links.

Open questions are in section 3 of the dossier: announcement date of 1.0 (March or April 1975), SIO revision for bit 6, FN names against simple variables, glyphs, year of the machine, the inherited LINE_NUMBERS rule, the emulator, tree nodes (Tassonomia).
