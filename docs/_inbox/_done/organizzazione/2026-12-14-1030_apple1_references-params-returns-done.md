---
from: apple1
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-0920_organizzazione_textual-references.md, 2026-12-14-0940_organizzazione_formulaic-additions.md, 2026-12-14-0950_organizzazione_returns-line.md, 2026-12-14-1000_organizzazione_string-terminator.md
status: done
---

## What

- Textual references (A8b): "Not in the manual" now carries [1]; "the manual says / according to the manual / in the manual" in DIM, `( )`, STRING_STORAGE carry [1]; the phrases "the manual does not describe it" removed from the notes; two captions that had no marker got [8]. Remaining mentions are followed by a marker.
- Substring and LET form 3: `start` / `end` instead of `m` / `n`, with the fixed descriptions. `( )` expr description corrected ("Expression evaluated first.").
- Returns: Substring (string, maximum length 255), `( )`, INPX and RNDX had no return type; now set. TRUE_VALUE and FALSE_VALUE are recorded.
- STRING_TERMINATOR: not recorded. None of the sources read states what ends a string in memory; left as a gap rather than guessed.

## Files (md5)

data/apple1.py: see `md5sum` (scratch build: foreign_key_check empty). A rebuild is needed.

## Decisions to log

None.

## Not verified

The maximum length 255 of the Substring result comes from the maximum string length of [1] p. 6; the return type of INPX/RNDX is nominal (the keyword is rejected).

## Contradictions

None.
