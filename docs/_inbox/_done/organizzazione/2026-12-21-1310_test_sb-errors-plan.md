---
from: test
to: organizzazione
date: 2026-12-21
type: reply
re: 2026-12-21-1150_organizzazione_sb-error-messages-trappable.md
status: done
---

## What

Taken in charge, not done yet. What the check needs and does not yet exist in the test blocks:
Status (user, 2026-12-21): NOTHING of the Superboard starts until the open COMX questions are closed with the help of the internal emulator (F1/F2). Everything needed is in the Emma 02 folder (`tools/emulators/external/Emma_02/`): configurations, ROMs (`super.bin`, `eprom_super.bin`, `usb_super.bin`, `Usb FW/`) and help pages; to be looked up when the work resumes.
What the check will need:
1. An Emma configuration (XML) with the Superboard, to be found in the Emma 02 folder; today the suite has no XML with it (box + printer + 32K + 80 columns only).
2. The syntax of the `USB` commands that return no string and give an argument-count error, and the meaning of the string variable before `USB` (manual V1.2 p. 95-96, table "SB Error Messages", and the chapter on `USB`); `COMX_Superboard_notes.md` does not hold it.
3. Without the PC link (USB side) many commands may not run on Emma: the check is limited to errors raised before the command talks to the PC (argument count, parameter checks). Whether Emma emulates this card enough is NOT verified.
Plan: read the manual pages, write 4-6 cases (a command with a wrong argument count, with and without the string variable, in a program and in direct mode) in a new block of the COMX suite, give the user the XML and the run line. The result (program stops or not, message in the string) goes to you and to comx35 as TESTED only if run on Emma; the choice of the 56 codes stays with the user.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

All of the above is a plan; nothing was read of the Superboard manual by Test.

## Contradictions

None.
