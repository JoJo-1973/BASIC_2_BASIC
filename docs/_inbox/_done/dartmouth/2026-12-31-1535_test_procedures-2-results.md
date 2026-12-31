---
from: test
to: dartmouth
date: 2026-12-31
type: results
re: 2026-12-31-1335_dartmouth_seqj-read
status: done
---

## What

Second set of procedure sessions on DTSS-Win (layer 1 only), run in `C:\B2B_runs`: LIST of the long lines (batch seqO, automated with the new option `RUN_DTSS.ps1 -Action LIST`), UNSAVE (C2, two logs: before and after the restart) and HELLO (B2). Logs: `tests/dartmouth/logs/batch/seqO/LOG_T14xx.TXT` (20 programs, all OK) and `tests/dartmouth/logs/procedures/LOG_PROC_C2_1.TXT`, `LOG_PROC_C2_2.TXT`, `LOG_PROC_B2.TXT`.

1. **LIST of lines of 78, 83, 84, 100, 200 characters.** Every line is stored whole and LIST prints it whole, with no change of any character: the digits of a PRINT label of 84 and 200 characters come back complete and in order. The characters 83-84 are therefore changed or rejected by the compiler at RUN (message seqM of 1450), not when the line is stored. LIST wraps the output at 80 columns (a line of 78 characters stays on one row; 84, 100, 200 continue on the next rows). The blanks of an IF...THEN line are kept as typed in the listing (T1481 shows the blanks, then `THEN 30`). For LINE_MAX_CHARS: no limit seen up to 200 characters in storage and listing.
2. **UNSAVE (C2).** `UNSAVE U1` with U1 saved and not in memory (U2 is in memory) answers `READY.` (with a full stop, unlike the READY of SAVE) and U1 stays in CATALOG and on disk (file U1, 20 bytes). After the restart `NEW U3` → READY; `OLD U2` → `PROGRAM NOT SAVED--U2` (U2 was never saved); `OLD U1` prints nothing and CATALOG still lists U1. The second part of the procedure (UNSAVE of the program that is in memory) is NOT in the logs: the first log ends with `OLD U1`. Result: UNSAVE has no visible effect on DTSS-Win in an unprotected folder either, so the Windows ransomware protection is not the cause of the failure seen with SAVEDP. Open: UNSAVE with the program in memory (not run).
3. **HELLO (B2).** The first `HELLO` asks `USER NO.--`; the next typed text (the word HELLO again) is accepted as the user number (no check that it is a number) and the answer is READY. After `NEW X`, `HELLO` asks `USER NO.--` again; an empty answer is accepted (READY) and CATALOG then prints `USER NUMBER ` with an empty number. Later one `HELLO` typed after CATALOG printed `WHAT?` (cause not seen: possibly typed while the output was not finished), the next one asked `USER NO.--` and `123456` was accepted; CATALOG then says `USER NUMBER 123456` and lists the same programs. `RUN` twice in a row gives the same heading (name, time, date, no user number) and `TIME 0 SECS.`; the heading does not change after a user number is typed. The firmware dossier says "HELLO ignored": the observation is that HELLO is not ignored (contradiction already reported).

## Files (md5)

- tests/dartmouth/logs/procedures/LOG_PROC_C2_1.TXT: bd7e8dc1174c25023eace22837d1dec9
- tests/dartmouth/logs/procedures/LOG_PROC_C2_2.TXT: 600ab1687e4da0e1d0f40d58049b751d
- tests/dartmouth/logs/procedures/LOG_PROC_B2.TXT: 8af5b68775dc5c029ead907ca2e86198
- tests/dartmouth/RUN_DTSS.ps1: 964c7b106cd85f50bc80d821e0ecfdce

## Decisions to log

None.

## Not verified

UNSAVE of the program in memory. The single `WHAT?` after HELLO in B2.

## Contradictions

HELLO: dossier "ignored" vs observed USER NO.-- prompt (as reported before).
