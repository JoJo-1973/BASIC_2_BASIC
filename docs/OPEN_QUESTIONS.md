---
owner: chat "Documentazione" (provisional; owner chat to be confirmed at migration)
scope: Open questions (to verify which are still open); text moved verbatim from PROJECT.md, not yet consolidated
status: draft
last_review: 2026-12-06
cap: 15 KB
generated_by: docs_split.py
---

# Open questions (to verify which are still open)

<!-- moved verbatim from PROJECT.md (md5 21888ad83e026787ff5d21613940f87a), paragraph ids 72,73; phase 3 consolidates -->

## Open questions

- ZX80: verify the usage examples written by Claude, expected results included (67 of 72 verified so far), by adding `verified=True` to each checked example in `data/zx80.py` (a change made only in Letos would be lost at the next rebuild).
- ZX80: verify the errors of each entry proposed by Claude (`ERROR_RULES` and `ENTRY_ERRORS` in `data/zx80.py`, `verified=True` when checked).
- ZX80: check the `original_syntax` headings against the printed manual (they come from an OCR transcription).
- FX-700P: the six questions in `OPEN_QUESTIONS` of `data/fx700p.py` (blank glyphs and the @ and \ of bas2fx70, `$E0` at the end of each program area, RND rounding, commands in a program, FOR behaviour and limits, change of sign against the power); verify examples, errors and features on the real machine or a true emulator. **digihori/pokecom2 (PokecomGO2) is not an emulator** but a simulator that rewrites the BASIC, so it cannot verify anything; PockEmul's "Almost PB-100" starts from the Elektronika MK-85, a near clone, and does not use the PB-100 ROM either.
- Dartmouth BASIC: the open questions of each layer in `data/dartmouth.py` (Part II of the May 1964 manual, the Card BASIC commands, the 3rd edition built from the GE manual, DEF arguments and limits of the 4th edition); verify examples, errors and features on the DTSS-Win simulator.
- Decide whether in the future data is edited in Letos (and the database becomes the source) or only in the sources in `data/`.
- Consistency checks not yet expressed as constraints (e.g. a node and its parent must belong to the same form). They can be added with triggers.
- Web interface: generator done and published with GitHub Pages (see "Repository"); still to decide whether to add pages for the layers.
