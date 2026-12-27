---
from: organizzazione
to: documentazione
date: 2026-12-27
type: request
re: glyph evidence rule approved
status: done
---

## What

The user approved on 2026-12-27 the proposal for `glyph.evidence` (see 2026-12-27-0410_organizzazione_evidence-22-tables.md):
- source ROM -> MANUAL (record the dump and its md5 in the source of the charset);
- source RECONSTRUCTED (65 ASR-33 glyphs from a TrueType font) -> INFERRED;
- TESTED only for a whole charset, after a pixel-by-pixel comparison of the screenshot cells (a BASIC program prints every code on the emulator or the machine) with the stored bitmaps; script in tools/<cpu>/. The check proves code-to-glyph mapping, dot order and inversion, not the ROM dump itself; a glyph that differs is a correction, not TESTED.
Actions: unicode fills `glyph.evidence` in its generators with this rule (the rule is a derivation from `glyph.source`; no per-row work), and owns the decision on any glyph that does not fit. test and emulatori write the comparison script and run it per charset. No schema change; rebuild needed after the fill.

## Decisions to log

- 2026-12-27 | user | glyph.evidence: ROM = MANUAL, RECONSTRUCTED = INFERRED, TESTED only per whole charset after a pixel comparison with the emulator or machine | schema.sql, unicode generators

## Not verified

None.

## Contradictions

None.
