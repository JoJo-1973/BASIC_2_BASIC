---
from: zx80
to: organizzazione
date: 2026-12-20
type: answer
re: 2026-12-20 keywords-abbreviation (1145, 1147) and trappable-rule (1147)
status: done
---

## What

Done in `data/zx80.py`; `data/zx80.sql` regenerated; ZX80-only scratch build: foreign keys ok. Rebuild is the user's.

- Abbreviations: checked one by one that each of the 40 former abbreviation rows has a `key_code` row with the same keyword, plane and key: 0 differences. With the user's confirmation the generator no longer writes `abbreviation` rows (all 48 keywords, the 8 empty ones included; the dictionary is removed).
- Keyword notes (G15): removed "typed letter by letter, it has no token", "Symbol: code used in the program" and "Code used in the program (on screen n)". Kept the notes of `"`, `**`, `>` and `<` (they say something the table does not).
- Errors: `trappable` back to 1 on all ten reports; the note of the table ERRORS now says "No statement traps errors (INFERRED from the list of statements). [1]". BREAK is report 0 in the ZX80, not an error of its own, so there is no separate row.

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
