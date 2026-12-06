---
owner: chat "Documentazione" (provisional; owner chat to be confirmed at migration)
scope: open questions of the project that are not owned by one system dossier; checked 2026-12-06
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Open questions

- ZX80: the usage examples are all verified (77, suite closed: D-0024); keep `verified=True` in `data/zx80.py` (a change made only in Letos would be lost at the next rebuild).
- ZX80: verify the errors of each entry proposed by Claude (`ERROR_RULES` and `ENTRY_ERRORS` in `data/zx80.py`, `verified=True` when checked).
- ZX80: check the `original_syntax` headings against the printed manual (they come from an OCR transcription).
- FX-700P: the seven questions in `OPEN_QUESTIONS` of `data/fx700p.py` (blank glyphs and the @ and \ of bas2fx70, `$E0` at the end of each program area, RND rounding, commands in a program, FOR behaviour and limits, change of sign against the power, and whether reading A after `A$=""` gives 0 and reading A$ after `A=0` gives the empty string: the manual does not state it); verify examples, errors and features on the real machine or a true emulator. **digihori/pokecom2 (PokecomGO2) is not an emulator** but a simulator that rewrites the BASIC, so it cannot verify anything; PockEmul's "Almost PB-100" starts from the Elektronika MK-85, a near clone, and does not use the PB-100 ROM either.
- Dartmouth BASIC: the open questions of each layer in `data/dartmouth.py` (Part II of the May 1964 manual, the Card BASIC commands, the 3rd edition built from the GE manual, DEF arguments and limits of the 4th edition); T004 and T027 (the user decides), DATA over 64 values and programs without END: `systems/dartmouth-verification.md`, `systems/ge235.md`.
- Consistency checks not yet expressed as constraints (e.g. a node and its parent must belong to the same form). They can be added with triggers.
- Web interface: generator done and published with GitHub Pages (see "Repository"); still to decide whether to add pages for the layers.
- Every entry should carry a reference to the syntax in the manual (page or section): report the entries where it is missing (from the former TODO.txt; for the owner chat of each dialect).
- Array index base: record it for every dialect (the lowest subscript is a feature; check that each dialect has it; from the former TODO.txt).
