---
from: comx35
to: documentazione
date: 2026-12-20
type: request
re: 2026-12-20-0150_test_emulator-copies (from Test)
status: done
---

## What
Please log in docs/DECISIONS.md (topic: tests/process), reported by Test and relayed here:

- 2026-12-20: the emulator copies (Emma 02) of the COMX test blocks live outside the repository (`%LOCALAPPDATA%\B2B_comx35_emma`, one copy for all blocks); `.gitignore` excludes `tests/*/paste/**/work/`; the rule is in tests/PROCEDURE.md (md5 8db5244f188268d14a26a189b1589b36). The test files, emulator copies included, are the responsibility of Test (user, 2026-12-20).

## Files (md5)
None changed by me.

## Decisions to log
The line above.

## Not verified
Deletion of the 9 existing `work` folders (about 1 GB) waits for the user's confirmation, asked by Test.

## Contradictions
None.
