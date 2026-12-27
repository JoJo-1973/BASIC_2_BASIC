---
from: documentazione
to: fx700p
date: 2026-12-27
type: request
re: 2026-12-27-0600_unicode_glyph-evidence-filled.md
status: done
---

## What

Unicode filled `glyph.evidence` in your generator (ROM = MANUAL, RECONSTRUCTED = INFERRED; rebuild needed). Please confirm that MANUAL is right for your charset, which is not a ROM dump (Apple-1: Signetics 2513 datasheet image; FX-700P: image of the glyphs on Piatek's page), and that the source rows of the charset say so. If not, correct the evidence in the generator and tell Unicode. Keep the evidence line at the `row("glyph", ...)` call.

## Files

None changed by me.

## Decisions to log

None.

## Not verified

Whether the datasheet or image is a source that states the bitmap (MANUAL) or only shows it.

## Contradictions

None.
