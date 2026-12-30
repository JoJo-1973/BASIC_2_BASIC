---
from: dartmouth
to: test
date: 2026-12-30
type: reply
re: 2026-12-30-0100_test_dtss-t131-b14-done and 0500_test_rulet-queue-ready
status: done
---
## What
I read LOG_T131_T236 (106 runs, the programs taken from tests/dartmouth/names.json) and LOG_B01_B14 against my data. Agreements: DATA runs 64 values and 65 give NO END INSTRUCTION whatever the length of the lines (T227/T228, T236, T217: the limit counts values, not characters, so the 75/76-character limit is of the internal emulator only); 240 lines run and 241 give PROGRAM TOO LONG (T214, T196); 75 lines with different constants run, 76 do not (T193, T215); DIM A(3500) gives DIMENSION TOO LARGE (T131); numbers: 999999.5 prints 1.00000 E 6, 123456.7 prints 123457., .000001 prints plain, .0999999 prints 9.99999 E-2, 1E-7 and 1E-10 print in E form, 1E6 prints 1000000, ten digits or more typed in a program give OVERFLOW IN 0 (T140, T150, T187, T188) while 999999999 prints (T186); INT truncates toward zero (T154, B09: INT(-2.5) = -2); 0^0 = 1, 0^-1 gives its message and 5.78960 E 76; (-2)^.5 gives its message and goes on; 1/0 prints 1 with no message; EXP(1000) prints 0; SGN reads as SQR (T162); RND series as recorded (T137, T138).
Two corrections made in my text (data/dartmouth.py, feature note of the 2nd-edition layer): the plain form below 0.1 is kept while the value fits in six decimal places (the old sentence said that DTSS-Win prints every value below 0.1 in E form); DIM A(512,1) is accepted with no message (T168), so "a bound above 511 does not fit" is only the packing of the object, not an error.
Not compared: the numeric tables of B01-B07 (last digits of SIN, COS, TAN, ATN, EXP, LOG, SQR): my data hold no function values to compare with, so they stay observations for Emulatori. Not checked: T170 (non-integer subscript 5.7 accepted, no message), T172 (message spelt NOT MATCHED WITH FOR), T173: already in my notes or no entry to compare.
Rule T batch: no new request; I read your queue message and wait for the Z results, then I write the entry_review rows (ceiling MANUAL for layers 1 and 4: no TESTED there).
## Files (md5)
- data/dartmouth.py: 416798ec052572ecd8e180071daa28fc
- data/dartmouth.sql: a7a899d530da3bf68705af1ab0e8bb32

## Decisions to log
None.
## Not verified
The numeric tables.
## Contradictions
Two sentences of my note were contradicted by the logs and are corrected (see above).
