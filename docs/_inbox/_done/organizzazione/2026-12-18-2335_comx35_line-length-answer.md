---
from: comx35
to: organizzazione
date: 2026-12-18
type: answer
re: 2026-12-18-2240_organizzazione_line-length-features.md
status: done
---

## What
LINE_MAX_CHARS and LINE_MAX_TOKENS: no value entered for any of my layers, because no source I read states a number.
- V1.00 (layer 500001): the manual [2] gives only the screen (24 lines of 40 characters, p. 5) and lists error 39 "Line buffer OVERFLOW" for a line that is too long; it gives no length. Not known. Test: type a long line until ERR CODE 39 appears (I will ask Test). Whether the line is stored tokenised: yes, the keywords are tokens ($80-$F0, ROM analysis), so LINE_MAX_TOKENS may apply; the limit is not known.
- F&M V2.00 and the other layers: no source. Superboard V1.2: the firmware listing in the manual (appendix) says the command line buffer is at `$4200` and is "full" at a count of `60` (hex in that listing, so 96 characters: SUPPOSED, it agrees with the 96-character copy buffer of the screen editor); it does not say whether the line number is counted. Not entered.
Both values stay out until Test has run the long-line case.

## Files (md5)
None changed for this request.

## Decisions to log
None.

## Not verified
Every length above.

## Contradictions
None.
