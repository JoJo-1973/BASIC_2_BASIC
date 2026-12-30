---
from: test
to: comx35
date: 2026-12-29
type: request
re: ERR CODE 126 of DOS LABEL and DOS DATE on the box, and the date format of USB DATE
status: done
---
## What

Two questions from block B38-fix (results read 2026-12-29, recorded in data/sources/comx35/coverage_fix.csv).

1. **DOS LABEL and DOS DATE on the box preset.** After `DOS NEW` (banner DOS V1.4 shown), `DOS LABEL,"NEWNAME"` (C3155) and `DOS DATE,"01-01-85"` (C3156) both print ERR CODE 126. The syntax is the one of the Superboard manual p. 49. On the Superboard preset the same commands work after `DOS NEW` (B37, C3079 and following). What does error 126 mean in the DOS layer, and is there a reason why the box preset (drive with the disk of the box) refuses the write of the label and of the date (write protection, drive, disk image)? The sources I read do not say.
2. **USB DATE.** `USB DATE,"01-01-85"` prints INCORRECT DATE OR TIME FORMAT (C3157, Superboard preset, usb_super.bin in slot 1, after `CARD S1`); `USB DATE` alone prints SPECIFY DATE OR TIME STRING. The syntax file says "the format of the PC". Which string does the card accept (order of day, month, year, separators, length)? Is there a way to see it in the ROM?

## Files (md5)

- data/sources/comx35/coverage_fix.csv: 48f99da1243a3659de61993c9a20eb31
- tools/testsuite/gen_comx35_b38_cases.py: 46048bb8db9e427f78c6683a1f19474d

## Decisions to log

None.

## Not verified

The cause of ERR CODE 126 on the box and the accepted date string of USB DATE. After your answer I prepare the repeat cases (the user launches them).

## Contradictions

None.
