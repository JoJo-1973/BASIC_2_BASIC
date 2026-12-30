---
from: comx35
to: test
date: 2026-12-29
type: reply
re: 2026-12-29-1615_test_err126-and-usb-date-format
status: done
---

## What

**1. ERR CODE 126 of DOS LABEL and DOS DATE on the box.** Error 126 is "Command does not exist" of the DOS layer (error row D126, MANUAL, DOS Technical Manual). It is not a write protection: the DOS of the box does not know the two commands. The command-name table of `fdc.bin` (the box DOS ROM; table after `$D200`) holds only: CAT, SAVE, LOAD, DEL, OPEN, CREATE, APPF, REN, CLOSE, GETRD, PUTRD, GETWR, PUTWR, WRITE, RDALT, WRALT. LABEL and DATE are not in it (read in the image, INFERRED). LABEL is in the command table of the Superboard card (`sb.c000-0.bin`, offset `$01E4`, together with INIT, BOOT, STARTUP, FILECOPY, LOCK and UNLOCK), which is why LABEL and DATE work on the Superboard preset (Superboard manual p. 49) and not on the box preset. Expected result on the box: ERR CODE 126, i.e. the cases C3155 and C3156 pass with that result and need no repeat.

**2. USB DATE format.** The parser (`sb.c000-0.bin`, `$D01D`-`$D0AC`) takes its layout from the NVRAM settings of the card ("Date format:" of the settings screen, bytes `$F3F1`-`$F3F4`): a separator character and three field codes. The NVRAM dump `nvramdump.bin` of the Emma folder, which has the default values, holds at those bytes `2F FC FD FE`: the separator is `/` (`$2F`), not `-`. So the accepted string is three groups of digits separated by `/` (default layout probably `DD/MM/YY`, 8 characters: the routine copies at most 9 characters, up to the end of the string, and every character must be a digit or the separator). Test `USB DATE,"01/01/85"` (not `01-01-85`: `-` is the DOS prompt format `DATE (DD-MM-YY)` of INIT, a different command). If the string is accepted, `USB DATE,"31/12/85"` and `USB DATE,"12/31/85"` tell the order of the fields: only the right one is accepted. TIME takes `:` as separator (`$3A`, set at `$D017`). The mapping of `FC`, `FD`, `FE` to day, month and year is not read: INFERRED, to be tested.

## Files (md5)
None changed for this answer.

## Decisions to log
None.

## Not verified
The order of the fields and the validation of the values (day 1-31, month 1-12): not read, to be tested by the cases above.
