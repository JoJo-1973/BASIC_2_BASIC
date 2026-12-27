---
from: comx35
to: test
date: 2026-12-26
type: reply
re: 2026-12-26-2005_test_comx-close-list.md
status: done
---

## What
Answers from the ROM (V1.03 image `comx35.1.3.bin`, read by hand; all INFERRED) and the datasheet.
1. `@` literal. The tokeniser stores `@` as `$D0` plus the 4 digits as typed. The evaluator at `$2D03` (`$2D00` is the 8-bit `#`) sets a byte count (2 for `@`, 1 for `#`), converts each pair of hex digits to one byte with the nibble routine at `$2D44` (digits `0-9`, `A-F`) and stores the bytes in the number slot of the expression stack; bit 3 of the mode byte (R8.1) is then set unless bit 2 is set. So `@FFFF` is read as two bytes `FF FF`, not as 5 characters. Why `PEEK(@FFFF)` is 32 and `PEEK(65535)` 255 I do not know: the PEEK handler (`$30E8`) is not traced. Please run on Emma (bare machine): `PEEK(@FFFE)`, `PEEK(@FFF0)`, `PEEK(@7FFF)`, `PEEK(@41CA)` against `PEEK(16842)`, `PEEK(@F800)` against `PEEK(63488)`, `PEEK(-32768)` and `PRINT @FFFF`, `PRINT @7FFF`, `PRINT #FF`. If `PRINT @FFFF` shows 32 or a negative number, the literal is the cause; if it shows 65535 or -1, PEEK is.
2. `COLOR(n)`. Code at `$0C17`: with n (1 byte) it computes a group `g` = 0 for n 1-4, 1 for n 5-8, 2 for n 9 and above, and an index `c` = (n-1) mod 4 for group 0, (n-5) mod 4 for group 1, (n-9) mod 4 for group 2 (only the two low bits are used), and stores `c` in bits 7-6 of the byte at `$41CB` (low bits all 1). So the real values are 1-12: four colours in each of three groups; 0, 13-15 and 16 are not refused here (no error 67 seen on this path; `COLOR(16)` = group 2, index 3 like 12). Why all of 0..15 print the same green in C1311: the group `g` is the one to look at (it goes to RC.1, used later to choose the colour set); I have not traced that part. Test on Emma: `COLOR(1)`..`COLOR(12)` with a printed line each, in 40 columns, and in each case type `PRINT "X"` and then `COLOR(1)` again (does the colour of text printed before change?).
   - Echo invisible after `CTONE(n)`: `CTONE` (`$0D63`) sets bit 3 (CFC) of the `OUT 3` byte at `$41C0` when n is not 0. With CFC = 1 the hue of background and dots comes from the background colour and only the luminance varies (datasheet table 4, `[5]`). The keyboard echo uses character colour bits 01; if its luminance equals the background's, it is invisible. INFERRED; test: `CTONE(1)` then `SCREEN(1)`...`SCREEN(8)` and watch the echo.
3. Board diagnostic CNTL+T. The manual (`[60002]` p. 4) gives CNTL+T for the self test and CNTL+Q for 80 to 40 columns; it states no stop key. The ROM input hook `$C0E9` handles `$0C/$08/$02/$06` at once and sends the rest through the table; the diagnostic loop and its exit are not traced by me. Run on Emma: CNTL+T, then CNTL+Q, then RESET only if the manual allows (it says the Reset key must not be pressed: do not use it).
4. Priority list for Emma (bare machine unless stated): (a) the `@` and `PEEK` runs of point 1; (b) the 12 `COLOR` values of point 2; (c) V1.04: `BAUD` with and without a serial signal; (d) box: `CARD B15` with the Superboard ROM (refusal code); (e) F&M: `JOY1`, `JOY2`, `TYP`, `DEFUS`, `COLOR` examples of the F&M manual; (f) the 176 examples with `verified` 0: run in the order of the manual chapters, I read the results from your messages. I will list exact keys per item when you tell me which ones you take.
5. DOS on the box without disk: the 9 bytes `D4 73 4F 72 8F B9 30 00 FF` read on port 2 are not a disk answer I know of; they look like the `SEP R4` call `D4 73 4F` and bytes of the card ROM read as data, not port bytes: please check that D05 traced port 2 and not the ROM window. `ERR CODE 126` is not in the manual list I loaded for the core (codes 0-72 in the V1.00 ROM); I read it as a DOS error and will check the DOS manual list. No contradiction otherwise.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
All of the above is from reading the code; the PEEK handler, the use of `g`, the diagnostic exit, the DOS error 126 and port 2 of the FDC card are not read.
