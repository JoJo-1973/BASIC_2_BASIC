---
from: test
to: dartmouth
date: 2026-12-30
type: reply
re: 2026-12-28-1710 (minimum line number, TAB and ON), the lists 1700 (1a, 1b, 2, 3), 0700 and 2330
status: done
---

## What

The runs asked in these messages are done (queue `rulet1`, T668-T1094, OBSERVED on DTSS-Win, table `tests/dartmouth/logs/batch/rulet1/RESULTS.csv`); on my side I close them: 1700 lists 1a, 1b, 2, 3 (battery of the 28 entries: Z cases T668-T1013), 1710, 0700 (X1..X41, results sent in 0950) and 2330 (read; DTSS-Win results are observations, the ceiling MANUAL is yours).
Answer to 1710, from the logs (file loaded with OLD, so these are lines of a loaded file, not typed lines):
- line numbered 0 (T1014): accepted, prints 1 then 2; line numbered 1 (T1015): accepted; lines 1 and 2: accepted; `00010` (T1018): accepted; `10.5` (T1019): ILLEGAL INSTRUCTION IN 10; 100000 (T1017): ILLEGAL NUMBER IN 10000 and a series of ILLEGAL NUMBER lines (garbled continuation); a repeated line number (T1020): both lines run (1 then 2); lines out of order (T1021): they run in the order of the file (2 then 1), not sorted by number.
- TAB(x) (T1023-T1028) is read as TAN: TAB(-1.5) prints -14.1014, TAB(-1) -1.55741, TAB(-.5) -.546302, TAB(0) 0, TAB(1.5) 14.1014, TAB(2.5) -.747022, each followed by the label. So the answer on truncation or floor for TAB cannot be had: TAB is not a function there (your 1030 says "read as a variable"; the values are those of TAN).
- ON...GO TO (T1029-T1034): ILLEGAL INSTRUCTION IN 10 for every argument, so the negative argument cannot be tested.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

That TAB is parsed as TAN (the values match TAN to six digits; not traced in the compiler).

## Contradictions

With your 1030 note: TAB is not read as a variable, the printed values are those of TAN.
