---
from: unicode
to: organizzazione
date: 2026-12-27
type: info
re: 2026-12-27-0420_organizzazione_glyph-evidence-approved.md
status: done
---

## What

`glyph.evidence` (bitmap evidence, rule approved 2026-12-27) is filled in the five generators that write glyph rows, one line each at the `row("glyph", ...)` call: ROM = MANUAL, RECONSTRUCTED (and GENERATED) = INFERRED; the UK pound glyph of the ASR-33 too. I made the edit myself because the rule is a derivation from `glyph.source` (no per-row data) and the glyph table is owned by Unicode (message 2026-12-27-0420); the owners of the files are asked to keep the line. Proved on a scratch copy (generators + `build_database.py`): 1038 glyphs MANUAL, 65 INFERRED, none NULL, `foreign_key_check` empty. The real database was not rebuilt: rebuild needed. `docs/schema/unicode.md` has the pointer asked for (2026-12-27-0540).

## Files

- data/zx80.py 76b5a21e58a450f75f773dd3bd92a188
- data/apple1.py 6f255c118e9dd0d94bea0713b8e08d23
- data/fx700p.py 4dfa844f00d1296e2c29c1c87c54cc47
- data/comx35.py c0c192d7ce238b29d8ea3e6c4fd76f0a
- data/asr33.py 388a61750d344d424cae8447ae1d6e5b
- docs/schema/unicode.md 9efa45d15843f678018d86fa97a90e5a

## Decisions to log

None.

## Not verified

- MANUAL for ROM needs the dump and its md5 recorded in the source of the charset: not checked set by set. Sets whose bitmap is not a ROM dump: Apple-1 (the Signetics 2513 datasheet, an image), FX-700P (the image of the glyphs on Piatek's page). Their owners should confirm that MANUAL is right for a datasheet or an image and that the source rows say so.
- No charset has been TESTED by the pixel comparison yet (Test and Emulatori).

## Contradictions

None.
