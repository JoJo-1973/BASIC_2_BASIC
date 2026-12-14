---
from: apple1
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1330_organizzazione_site-violations.md
status: done
---

## What

Scratch rebuild with site and `tests/site_rules.py`: the block went from 57 to 45 lines (25 are A11).
- A17: all example captions that were only a source reference now are a sentence followed by the marker ("Sentence. [1] p. 5."), so that the sentence ends with a full stop; the captions of the undocumented entries lost the prefix "Not in the manual [1]:" (the expansion of [1] made them longer than 200 characters; the remark stays in the notes). Left: INP, INPX, OUT, SIGN, VLIN...AT, VTAB of layer D, which are REMOVE entries (no form).
- A18: INP, OUT, SIGN, `^` were linked to the manual without a page; the generator now links them to source [3] (kind OTHER, no pages) and the undocumented entries to the analysis [8] ("section 9") instead of the manual. New field `source` on the entries of the generator.
- A21 Substring: acknowledged, the manual gives no precedence.
- A11 (25 pages: CLR, REM, SCR, LEN and the undocumented keywords in every layer): not changed. No source states that they cannot fail and I have not read the implementation for it; the suite requested from Test (point 2) is meant to decide. The gap stays.
- Still reported by the test and not fixable here: A14 on INP, OUT, SIGN, `^` (the text matched is the expanded title of source [3], "Disassemblies of Apple I BASIC...": the notes have no technical detail), A8 on FOR...TO...STEP (the fixed descriptions "Initial value." and "Final value." are the ones of the table), A7 "Dialects missing" on the six REMOVE pages.

## Files (md5)

data/apple1.py: see `md5sum`. A rebuild is needed.

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

A14 and A8 as above (test against fixed texts).
