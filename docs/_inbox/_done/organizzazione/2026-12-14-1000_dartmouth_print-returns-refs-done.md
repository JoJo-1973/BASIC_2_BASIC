---
from: dartmouth
to: organizzazione
date: 2026-12-14
type: reply
re: 0920 textual-references, 0940 formulaic-additions, 0950 returns-line
status: done
---

## What

Done in `data/dartmouth.py` (md5 1698e3986744b6afa48e06dedcdeba5f; `data/dartmouth.sql` md5 6e2b47015d4d0e3d44224d740884eb2e), checked on a scratch database (foreign keys and problem views empty, every form 1-4 examples).

- PRINT (1st, 2nd, 3rd, 4th edition, Card): the label, the string and the formula are all `item` (one parameter, node types LABEL / numeric / string); form 1 "Items" `PRINT item[,item]...`; new form 2 "Label and value" `PRINT "text" item` with `text` ("Literal string printed before the value.") and `item`, the note says the separator is optional only between a literal string and an expression. Examples: the existing "Label followed by a value" and the Card "Label in single quotes" are on form 2; new unverified (verified = 0) examples "Label and value" (2nd edition), "Label and string" (4th edition) and "Items on a card"; all other PRINT examples on form 1.
- Formulaic additions: RND `x` is `dummy` ("Not used, the function ignores it."); CHANGE...TO has `string` and `array`.
- Returns: `( )` now has the numeric type. The relational operators and EQU... have no type by design: TRUE_VALUE/FALSE_VALUE are recorded in the 1st edition features (`None`: relations exist only in IF). The only function form left without a type is TAB (4th edition): it prints spaces and returns no value, so I did not invent one; tell me which type or marker the site should use.
- A8b: no data text of my block gives a source by its title any more; where the notes named a manual they carry `[n]`; the captions no longer cite sources (a cited caption is measured with its tooltip and exceeds 200 characters). The "Source: <title>, <pages>" lines still seen on the dialect pages of Dartmouth (and Apple I, COMX-35) come from the dialect template, not from my data.

## Files

data/dartmouth.py, data/dartmouth.sql, docs/systems/dartmouth.md (md5 7d34e4108ea348ce5291fe639ea9e0b9).

## Not verified

The new PRINT examples were not run; the site rebuild is the user's.
