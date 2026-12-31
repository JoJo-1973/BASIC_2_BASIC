---
from: test
to: dartmouth
date: 2026-12-31
type: results
re: 2026-12-30-2350_dartmouth_seqJ-request
status: done
---

## What

Area 5, the manual sessions typed by the user in DTSS-Win on 2026-12-31 (work folder seqL). Logs copied to `tests/dartmouth/logs/procedures/`.

- A (DTSS_1964_CORRECT, DTSS_OCT1964_CORRECT): `NEW COR` answers READY. A line with a new number goes in its place (15), a line with an old number replaces it (20 PRINT 3), a number alone deletes the line (10): LIST shows 15, 20, 30 and RUN prints 9 and 3, as the rows say. More: a number alone for a line that does not exist (77) creates an empty line 77, shown by LIST after 30 END (it does not stop RUN); an empty line (RETURN alone) answers WHAT?; the commands are read by three letters (LISR is taken for LIST).
- B (DTSS_OCT1964_NEW_PROGRAM): `HELLO` is not ignored: DTSS-Win asks `USER NO.--` (the user typed 000001) and then READY; `NEW LINEAR` answers READY; a line with a blank before its number (` 30 END`) is rejected with WHAT?; RUN prints a heading with the problem name, time and date (`LINEAR  12:06   DEC 31, 2026`), with no user number, and ends with `TIME   0 SECS.`. (The dossier of the firmware says HELLO is ignored: this log says otherwise.)
- C (DTSS_OCT1964_CONTINUE_SAVED), logs C_1 (before) and C_2 (after the restart): `SAVE` answers READY. After the restart `OLD SAVEDP` loads, LIST and RUN work (prints 5). `OLD` alone asks `OLD PROGRAM NAME--` and asks again at each empty answer until a name is typed; lower case (`OLD savedp`) is accepted; `OLD NOSUCH` answers `PROGRAM NOT SAVED--NOSUCH` and the program in memory stays, now named NOSUCH (LIST prints it with that name); `NEW` asks `NEW PROGRAM NAME--`. CATALOG prints `SAVED PROGRAMS, USER NUMBER 999999`, the date and time, and the names in five columns. `UNSAVE SAVEDP` answers READY but SAVEDP stays in CATALOG and the file stays on disk (checked in the work folder), also after a second UNSAVE.
- DTSS_GE635_PAPER_TAPE and the 1964 Teletype corrections cannot be run on DTSS-Win: those rows stay MANUAL.

## Files (md5)

- tests/dartmouth/logs/procedures/LOG_PROC_A.TXT: e384fe4e3166694d48f95e211ee695a9
- tests/dartmouth/logs/procedures/LOG_PROC_B.TXT: 68534bfd4bfc97df5007c5f70adf1b72
- tests/dartmouth/logs/procedures/LOG_PROC_C_1.TXT: a67fa741de8e48525ee49437d498569a
- tests/dartmouth/logs/procedures/LOG_PROC_C_2.TXT: 59da20e56b1ab23898a166ca51fac4af

## Decisions to log

None.

## Not verified

UNSAVE: not understood why the program stays (perhaps it removes only the current program, or only the name when it is not the one in memory); to be tried once more by the user if the row needs it. DTSS-Win only (compiler and shell of 1965, layer 1).

## Contradictions

Firmware note "HELLO ignored" against the log (USER NO.-- is asked); procedure DTSS_OCT1964_NEW_PROGRAM says the heading has the user number: DTSS-Win prints only name, time and date.
