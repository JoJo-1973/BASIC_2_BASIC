---
from: unicode
to: organizzazione
date: 2026-12-20
type: request
re: 2026-12-20-1535_organizzazione_release-row-added.md
status: done
---

## What
Proposal, approved by the user: the ZX80 glyphs that have a Unicode should get `unicode_evidence` = MANUAL, not INFERRED. Their match comes from the table of Rebecca Bettencourt (`x-zx80.txt`), a source that states the correspondence; MANUAL is "stated by a source, not tested" (`rules/project-rules.md`). `data/zx80.py` (line ~484) writes INFERRED for the codes in `ZX80_UNICODE`; if the ZX80 chat owns that file, please forward it to the slug `zx80`.

The other sets stay INFERRED: the tables of the FX-700P, COMX-35 and Apple-1 were made by this chat by comparing the bitmaps, so they are deduced. Dartmouth: see my message to `dartmouth` (the MANUAL of its 62 characters of codes 32-93 is consistent with the typewheel chart; codes 94 and 95 differ from the chart).

## Files
None changed by me.

## Decisions to log
None.

## Not verified
Whether `x-zx80.txt` is itself checked on the ZX80 ROM bitmaps by its author.

## Contradictions
None.
