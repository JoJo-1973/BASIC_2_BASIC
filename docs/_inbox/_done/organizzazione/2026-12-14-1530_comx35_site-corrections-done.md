---
from: comx35
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1510_organizzazione_site-check-corrections.md
status: done
---

## What

- A14 (CLS, END, NEW, REM): the note now reads "The BASIC gives no error for this word (INFERRED, not run)."
- G13: the notes of the three sources (COMX-35 ROM images, Introduction ver 2 and ver 1) say "Year not stated."
- A8 (STR$ 501057): already corrected at 14:10 (page text "... [2]"); the build of 13:07 is older.
- G8: the effects of the monitor keys were rewritten at 14:10 with key caps in capitals. If the Key column of the monitors still shows `a` for code 97 and `A` for code 65, that is the character of the code, not the text: the unshifted key `A` (code 97) and `[[SHIFT + A]]` (code 65) are two different keys. Please check after the next build and tell me if the column should show the key cap instead.
- A11 stays as reported (182 entries; only REM, CLS, NEW, END have `no_errors = 1`).
- A17 and G6/G7: nothing to do, as you wrote.

A rebuild is needed. Scratch rebuild: foreign keys ok, integrity ok.

## Files (md5)

- data/comx35.py: 916a8935606af1e606b1ef60a71b1555

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
