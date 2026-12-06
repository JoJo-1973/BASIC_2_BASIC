# D-30 Executive (Phase Four, 5 Oct 1965) vs DTSS-Win shell

Source of the D-30 side: `data/sources/dartmouth/D-30 Exec.txt` (DATANET-30 Executive, author M. D. Busch).
Message texts are the comments next to each `OCT` word, checked against the following `ALF` words
(the first two characters of each message are packed in the `OCT` word).
DTSS-Win side: the TESTED facts recorded in dartmouth.py (logs of 2026-11-29/30).

## Command table (ICLST1, binary search, 3-letter identifiers)

BOOTSTRAP, BYE, CATALOG, DIAL, DUMP, EDIT, GOODBYE, HELLO, KEYBOARD, LENGTH, LIST, MONITOR, NEW,
NOTICE, NUMBER, OCTAL, OFF, OLD, ON, RENAME, RRF, RUN, SAVE, SCRATCH, STATUS, STOP, SYSTEM, S,
TAPE, TEST, TTY, UNSAVE, USERS, WARN, WRF, plus a carriage-return-only entry and dummy entries.

| Item | D-30 (1965) | DTSS-Win |
|---|---|---|
| LENGTH, SCRATCH | in the table | WHAT? |
| REPLACE, LISTNH | not in the table | accepted (LISTNH = LIST) |
| HELLO | in the table, login sequence | ignored |
| 3-letter identifiers | yes | yes |

## Messages

| D-30 text | DTSS-Win |
|---|---|
| WHAT... | `WHAT?` (empty RETURN: blank line + WHAT?) |
| NO PROGRAM. | `NO PROGRAM.` (same) |
| OLD PROBLEM NAME-- / NEW PROBLEM NAME-- | `OLD/NEW PROGRAM NAME--` |
| NEW OR OLD-- | not seen |
| PROGRAM NOT SAVED (label HERROR, followed by blanks) | `PROGRAM NOT SAVED--name` |
| PROGRAM NOT IN LIBRARY. (label LERROR) | not seen |
| NO ROOM IN SAVE STORAGE | not seen |
| PROGRAM TOO LONG. / PROGRAM SIZE LIMIT--ONLY CORRECTIONS BEYOND THIS POINT. | not seen |
| SAVED PROGRAMS, USER NUMBER xxxxxx | `SAVED PROGRAMS, USER NUMBER 999999` |
| OFF AT + time (from RTIME, then 14 line feeds) | `OFF AT` + date (user's observation, to be rechecked) |
| RUNNING TIME XXX0 SECONDS | not seen (the 1965 compiler prints MINS. SECS.) |
| STOP. / READY. | not seen |
| SYSTEM MALFUNCTION--TRY AGAIN. | not seen |
| YOU HAVE FORGOTTEN TO TYPE -HELLO-... | not seen (HELLO ignored) |
| USER NUMBER-- / SYSTEM-- / ENTER SYSTEM NAME-- / RETYPE SYSTEM NAME-- | not seen |
| ILLEGAL USER NUMBER/RETYPE IT-- | not seen |
| ILLEGAL ID NUMBER, ILLEGAL DISK ADDRESS., DISK ERROR | not seen |
| THERE HAS BEEN A MALFUNCTION. TYPE HELLO AND START AGAIN. | not seen |
| ENTER NOTICE MESSAGE, nn USERS AT hh-mm., CODED DATE IS xxxxxx | not seen |
| DISCONNECTED, TELETYPE NUMBER---, USER-- | not seen |

## Conclusions (provisional)

- DTSS-Win imitates the Executive in the 3-letter commands and in NO PROGRAM., WHAT..., SAVED PROGRAMS header and OFF AT.
- It differs in: PROGRAM instead of PROBLEM in the name prompts, LENGTH/SCRATCH refused, REPLACE and LISTNH added, HELLO ignored.
- This is the Oct 1965 Executive; later versions may have changed PROBLEM to PROGRAM, so the difference is not proof of a rewritten shell.
- To check: what DTSS-Win prints after OFF AT (time or date), and whether `PROGRAM NOT SAVED--` has a counterpart in the 1965 text after the blanks.
