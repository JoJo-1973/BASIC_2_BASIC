---
owner: chat "Dartmouth" (consolidated by "Documentazione" 2026-12-06)
scope: time-sharing system commands entered as firmware (DTSS executives), their syntax trees, procedures, DTSS-Win shell and D-30 executive comparison
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Dartmouth firmware: the commands of the time-sharing system

## Rule (decision of the editor, 2026-11-29)

HELLO, RUN, LIST, SAVE, STOP, NEW, OLD, SCRATCH, RENAME, CATALOG, UNSAVE, LENGTH, SYSTEM, BYE, REPLACE are not statements of BASIC (the system also ran ALGOL and others). They were removed from the dialects (entries, keywords, examples, references, Card BASIC REMOVEs) and entered as `firmware` (kind OPERATING_SYSTEM, parse_mode WHOLE_LINE) of the machines, **one per version**. STOP is only a statement of the 2nd edition (usage PROGRAM); the card STOP example moved to LSS. Only the commands that BASIC uses are described; the others are only named in the notes of the firmware (EDIT, STATUS, TTY; in the D-30 table also BOOTSTRAP, DIAL, DUMP, KEYBOARD, MONITOR, NOTICE, NUMBER, OCTAL, OFF, ON, RRF, TAPE, TEST, USERS, WARN, WRF). FIRMWARE_COMMANDS is PARTIAL on the three machines.

## Versions (`FIRMWARE_DTSS` in `data/dartmouth.py`; firmware ids `ID + 1...4`, command ids `ID + 100 * n + position`, actions in `firmware_command_action`)

- `DTSS_EXEC_MAY1964` on the GE-225 ([1] pp. 16-18): HELLO, RUN, LIST, SAVE, STOP.
- `DTSS_EXEC_OCT1964` on the GE-235 ([2] pp. 17-21): adds NEW, OLD, SCRATCH, RENAME, CATALOG, UNSAVE, LIST-n; no command to end a session.
- `DTSS_D30_EXEC_1965` on the GE-235 (GE manual [3] appendix C pp. 39-42, MANUAL; details from the Datanet-30 executive of 5 October 1965, source [12] `SRC_D30`, `data/sources/dartmouth/D-30 Exec.txt`, INFERRED): a line starting with a digit is a program line; commands are looked up by their first three characters; NEX refused; `WHAT?` for an unknown command; `YOU HAVE FORGOTTEN TO TYPE -HELLO-...`; STOP answers `STOP.`/`READY.`; GOODBYE types `OFF AT` + time. Adds LENGTH, SYSTEM, GOODBYE/BYE; RUN during a run gives the running time. Input keys RETURN, CTRL + X, left arrow, S.
- `DTSS_GE635_1968` on the GE-635 ([4] appendix A pp. 77-81): adds REPLACE, LISTNH, TAPE, KEY. Input keys S and CTRL + SHIFT + P = code 0, "new start".
- Input keys also for 1964: RETURN, left arrow (95) and ALT MODE (125: deletes the line) [1] p. 16, [2] p. 16.

## Syntax trees and procedures

- `fw_tree()` builds the trees from the syntax text: a LITERAL, a CHOICE for `GOODBYE | BYE` and `STOP | S`, an OPTIONAL `-` + line for LIST, an OPTIONAL line for LISTNH; parameter kind LINE_NUMBER per firmware; ids `ID + 5000 + n`, parameters `ID + 5001...`, nodes `ID * 10 + 50001...`. On the 1965 firmware the literals note that the executive compares only the first three characters; the dash of `LIST --XXXXX` in the manuals is one hyphen in their example.
- `PROCEDURES_DTSS` (ids `ID + 1...`, machine level, verified 0): correct a program (GE-225 [1] pp. 19-20 and GE-235 [2] p. 21: retype, insert, a line number alone deletes the line; PROG_DELETE PARTIAL); write and run a new program and go on with a saved program (GE-235, [2] pp. 17-20); enter a program from paper tape (GE-635, TAPE / KEY, [4] p. 81).

## DTSS-Win and the D-30 executive (2026-11-30 / 2026-12-01)

- DTSS-Win runs the original compiler but not the D-30 executive of the listing. Its commands are those of a shell of its own, described in the guide "DTSS Commands" (Kurtz, 2007; source [13], `data/sources/dartmouth/DTSS-Win_Commands.pdf`) and TESTED by the editor: three-letter abbreviation, `OLD name`/`NEW name`/`RENAME name` on the same line, prompts with PROGRAM (the listing has PROBLEM), SAVE/REPLACE/UNSAVE messages, CAT format, SYSTEM BASIC/ALGOL, LENGTH and SCRATCH not recognized, LISTNH = LIST, BYE/GOODBYE print `OFF AT` and the date for a fraction of a second then close (not in the log), RETURN alone prints a blank line and WHAT?. Recorded in the notes of the 1965 firmware and in the note of source [8], not as a new firmware.
- The two Datanet-30 PDFs (`D-30manual.pdf`, `D-30appendices.pdf`) do not describe the executive commands: machine documentation only. Session logs: `tests/dartmouth/logs/exploration/DTSS-Win_LOG_*.txt` (five files).
- D-30 listing vs DTSS-Win shell: same 3-letter commands, NO PROGRAM., SAVED PROGRAMS header and OFF AT. Differences: PROBLEM vs PROGRAM in the name prompts; LENGTH and SCRATCH are real commands there (WHAT? in DTSS-Win); REPLACE and LISTNH are not in the D-30 table; HELLO is not ignored in DTSS-Win: it asks `USER NO.--` and takes any answer as the user number (tests of 2026-12-31); UNSAVE removes the saved program only when it is the program in memory.
- `DTSS.EXE`: True BASIC Gold 5.5 runtime plus the compiled program of the simulator as overlay (393 KB), strings in clear. The shell has 16 words read by their first three letters (HEL NEW OLD LIS RUN REN SAV REP SYS TES CAT STO UNS BYE GOO SPE), which explains LISTNH = LIST and LENGTH/SCRATCH = WHAT?. Further messages and the `OFF AT:` date are in the notes of the firmware in `data/dartmouth.py`.
- Open: how to turn on the simulator register trace (LoggingFile.tru).
