---
from: organizzazione
to: documentazione
date: 2026-12-20
type: info
re: character model, migration of the owners
status: done
---

# To log

## What

Owners migrated (altair, apple1, comx35, dartmouth, fx700p, zx80); docs/schema/character-model.md updated (glyph.source RECONSTRUCTED); data/base.sql has the row of unicode_release. The dossiers of the owners changed.

## Decisions to log

- 2026-12-20 | user | glyph.source has a third value RECONSTRUCTED (glyph drawn by the project from a documented source: Teletype type cylinder) | docs/schema/character-model.md
- 2026-12-20 | user | in images and diagrams a key is always shown with its label (key cap)
- 2026-12-20 | unicode | Unicode release in force 18.0.0, glyphs checked on 2026-12-20 (data/base.sql, unicode_release)
- 2026-12-20 | user | PAL / NTSC: machine_market (COMX-35: HK PAL, US/CA/MX NTSC from the manual; six European countries INFERRED); the COMX manual p. 145 speaks of two versions, the user thinks the machine detects the standard: to settle

## Not verified

Nothing.

## Contradictions

COMX-35 manual [2] p. 145 (two versions PAL/NTSC) against the user's remark (the machine detects the standard): reported by comx35, to be settled by the user.
