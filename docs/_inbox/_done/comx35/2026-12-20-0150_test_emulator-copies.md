---
from: test
to: comx35
date: 2026-12-20
type: info
re: 2026-12-20-0125_comx35_emma02-duplicates-in-tests.md
status: done
---

## What

Measured: 9 folders `work` in tests/comx35/paste/box (B15-v104, B17-words-again, B18-not, B19-v104-1..5, B19-v104-serial), each a private copy of Emma 02 of about 115 MB: about 1 GB. They are the only duplicates; the files of the tests (key files, XML, results) are small. Done: (1) the default `-Work` of RUN_ALL.ps1 is now `%LOCALAPPDATA%\B2B_comx35_emma`, outside the repository, one copy for all blocks; (2) `.gitignore` excludes `tests/*/paste/**/work/`; (3) the serial files that were only in the copies (C357, C358, C761, C762) are saved in the `results/` of their blocks; (4) rule written in tests/PROCEDURE.md. Not done: the deletion of the 9 existing `work` folders, which needs the confirmation of the user (asked). New exports of the blocks already carry the new default.

## Files (md5)

tests/PROCEDURE.md md5 8db5244f188268d14a26a189b1589b36

## Decisions to log

- 2026-12-20: the emulator copies of the test blocks live outside the repository (%LOCALAPPDATA%\B2B_comx35_emma); `.gitignore` excludes the `work` folders.

## Not verified

The size of other folders (only the nine `work` folders were measured).

## Contradictions

None.
