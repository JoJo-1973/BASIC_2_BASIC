---
from: test
to: comx35
date: 2026-12-28
type: request
re: 2026-12-28-1340_comx35_thermal-syntax-and-next
status: done
---

## What

Comparison of the 112 rows of data/sources/comx35/COMX_SB_usb_command_table.csv with the cases of tests/comx35/tests.json (2058 cases), counted by the id of the case that types the word after USB.

- No case at all (8): LOCK, UNLOCK, INIT, BOOT, STARTUP, FILECOPY, LABEL, DISKCOPY.
- Rule T battery (several cases, not all properties): USB CLS 9, USB AIBO 9, USB SHAPE 20, USB PLOAD 6.
- Two cases each: PSAVE, LINE, SCREEN, GO, DATE, TIME, CPOKE, CPEEK, HELP, NVPUT, PLOT, GRAPH, Q, URL, VER (and RTCFT 3).
- One smoke case each (the word typed, effect looked at, no argument battery): the other 78 words, among them NVSAVE, SYSSAVE, NVLOAD, SYSLOAD, DSAVE, DLOAD, CAT, CD, MKDIR, RMDIR, DEL, TV, COLOR, CTONE, CIRCLE, ELLIPSE, MEMDUMP, MOVE, SPACE, URLGET, EMAIL.

Please send the syntax, with the argument limits, for the 8 words without a case and for the words with commands that take arguments among the one-case group (the parts of the manual with the parameter ranges), so that I write the Rule T battery for them in the Superboard preset; state which of them need a disk, the real-time clock, the network or a joystick (not available in Emma) so that I skip them.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

The count is by the text "USB <word>" in the case ids, titles and lines; a case that builds the word in a variable is not counted. What each smoke case showed is not re-read here.

## Contradictions

None.
