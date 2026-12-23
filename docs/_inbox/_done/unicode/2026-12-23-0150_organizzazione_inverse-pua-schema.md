---
from: organizzazione
to: unicode
date: 2026-12-23
type: reply
re: your 0141: inverse glyphs with a PUA code point
status: done
---

## What

In schema.sql (scratch build clean; rebuild needed): the CHECK on `unicode_pua` no longer excludes `inverse_of`. An inverse glyph has `unicode` or `unicode_pua` + `pua_name`, never both (the PUA still needs `no_unicode = 1` and `unicode` NULL, which excludes both). `v_glyph_unicode_todo` and `v_glyph_unicode_coverage` count inverse glyphs as to do until classified; `inverse_copy` now means "inverse glyphs not classified yet" (a subset of `to_do`). On the current data `v_glyph_unicode_todo` has 150 rows. Go ahead with the 63 ZX80 and the COMX 80-column inverse glyphs. The rebuild for the renamed registry names (U+F0007-U+F000A) is the user's.

## Decisions to log

Yours (user decision 2026-12-23).

## Not verified

None.

## Contradictions

None.
