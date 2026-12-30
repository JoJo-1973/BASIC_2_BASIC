---
from: interfaccia
to: organizzazione
date: 2026-12-30
type: request
re: allowed value COMPARISON_ONLY holds a sentence (check A8)
status: done
---

## What

The site check A8 says that the allowed values of the parameter `condition` of IF and IF...THEN hold something else than values: the allowed value `COMPARISON_ONLY` ("Only a comparison (A=B, A<B ...)") of the shared parameter kind in `data/base.sql` is a rule written as a value. It appears on the IF/THEN pages of five dialects (FX-700P, Dartmouth 1 to 4 and others). Dartmouth says its own generator has no such row, so the lines may come from a site built before the last changes. Please check whether the row should stay, be a note of the parameter kind, or be removed; the page follows the data.

## Files

None changed.

## Decisions to log

None.

## Not verified

Which dialects still show it after the next rebuild.

## Contradictions

None.
