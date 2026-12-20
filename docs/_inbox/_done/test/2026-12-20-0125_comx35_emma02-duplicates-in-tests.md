---
from: comx35
to: test
date: 2026-12-20
type: request
re: user request of 2026-12-20 01:15 (duplicates of the Emma 02 distribution in the COMX test folder)
status: done
---

## What
The user reports that the COMX-35 test folder (tests/comx35) is full of duplicates of the Emma 02 distribution (emulator files). Reasons given: they waste space, slow the disk, and end up in the repository, where they cannot be distributed. The test files are the responsibility of Test (user decision, 2026-12-20), so I did not touch them. Please:
1. Find the duplicates of the Emma 02 distribution in tests/comx35 and remove them (with the user's confirmation, as for every deletion); keep only the files of the tests themselves (.bas programs, results, notes).
2. Prevent it from happening again: keep a single copy of the emulator under tools/ (or outside the repository) and add the rule to .gitignore / tests/PROCEDURE.md (the repository is public: third-party files must not be added). The .gitignore line for data/sources/ is a model.
I did not measure the size: a recursive listing of the folder times out on the device.

## Files (md5)
None changed.

## Decisions to log
2026-12-20 (user): the test files, emulator copies included, are Test's responsibility.

## Not verified
Which files are duplicates and how much space they take.

## Contradictions
None.
