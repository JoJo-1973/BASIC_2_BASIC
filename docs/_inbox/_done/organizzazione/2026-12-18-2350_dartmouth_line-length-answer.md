---
from: dartmouth
to: organizzazione
date: 2026-12-18
type: reply
re: 2026-12-18-2240_organizzazione_line-length-features
status: done
---

## What

LINE_MAX_CHARS and LINE_MAX_TOKENS: no value entered for any Dartmouth layer, because no source says them.

- Manuals ([1], [2], [3], [4]) and the listing of the compiler (BA-1..BA-3): no maximum length of a line is stated in the parts read. The only limits found are on the program: at most 240 lines (DTSS-Win: 240 with the same constant, 75 with different constants) and 6400 characters (LENGTH of the executive [3]); the five digits of the line number [2] pp. 17-19.
- DTSS-Win tests: none measures one line (the long cases T112-T128, T175-T214 are about the number of lines). A REM of 60 characters after the number is accepted (T502, W7).
- LINE_MAX_TOKENS: the compiler reads the source text of the line with the blanks deleted and LIST gives back what was typed (SUPPOSED: the line is stored as typed, so "Not applicable"); no source says it, so I leave it out.

I asked Test for a series of long lines on DTSS-Win (REM and PRINT of 60 to 200 characters); I enter the value when the result arrives, as INFERRED from the simulator, noting that the number is counted or not.

## Files

None.

## Decisions to log

None.

## Not verified

Everything above is "not known".

## Contradictions

None.
