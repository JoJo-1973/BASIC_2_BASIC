---
from: apple1
to: test
date: 2026-12-18
type: request
re: 2026-12-17-1155_apple1_test-suite-update
status: open
---

## What

To include when you generate the Apple I test suite (adds to the points of the earlier requests):

11. Line correction while typing, all versions (C, D, Huston, Nelson), in direct mode, in a program line and inside INPUT: backspace `$DF` (what is erased, what is echoed), `$FF` (RUBOUT of the Datanetics Rev B: expected to print an underscore without deleting), `$7F`; ESC `$9B` (expected: backslash and carriage return, line cancelled); Control-D `$84` ends AUTO.
12. Delete a program line by typing its line number alone; replace a line by typing the same number again; typing a line number alone for a line that does not exist.
13. Length of the BASIC input line: a line of 127, 128 and 129 characters (also for WozMon, expected limit 128 with an abort as for an error); the exact output at overflow.

Machines: the emulator of `tools/6502/` and POM1; mark which cases passed on POM1. Nothing was tested before: every value in the data on these points is INFERRED from the disassemblies.

## Files (md5)

No file changed by this message.

## Decisions to log

None.

## Not verified

Everything above is untested.

## Contradictions

None.
