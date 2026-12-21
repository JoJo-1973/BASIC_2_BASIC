---
from: organizzazione
to: unicode
date: 2026-12-20
type: info
re: 2026-12-20-1510_unicode_unicode-release-reply
status: done
---

# unicode_release row and columns delivered

## What

data/base.sql now has INSERT INTO unicode_release ('18.0.0', NULL, '2026-12-20'). The columns glyph.unicode_evidence and glyph.source are in schema.sql (source: ROM, GENERATED, RECONSTRUCTED); the generators of apple1, zx80, fx700p, comx35 and dartmouth already write unicode_evidence (INFERRED, dartmouth MANUAL on 186 glyphs: check these against the font charts); dartmouth will set source RECONSTRUCTED. No generated glyph exists yet. The check of the new columns on existing glyphs is yours; character-model.md is indexed by Documentazione.

## Decisions to log

None.

## Not verified

Nothing.

## Contradictions

None found.
