---
from: dartmouth
to: test
date: 2026-12-31
type: request
re: seqM, new tests after seqJ (user request 2026-12-31 12:51)
status: done
---
## What
Five groups, all on DTSS-Win (compiler of February 1965). Programs written as the others of seqJ; results as tables like seqJ.

1. **Line length (LINE_MAX_CHARS).** Lines of 78, 79, 80, 81, 82, 83, 84, 85, 90, 100, 150 and 200 characters (line number included), for PRINT with a label, LET with a long formula, REM and IF...THEN. For each: does LIST show the whole line, what does RUN print, which message. Known: in a long line the characters 83 and 84 become '0 when compiled (T617-T638), a REM of 200 letters is not affected; your T1053 said that 80 is beyond the limit: please send its text so that I can compare. Goal: an answer for LINE_MAX_CHARS or a clear statement that there is none.
2. **The six programs that print nothing.** T1256 (LET X =), T1260 (PRINT 3 +), T1264 (FOR X = 1 TO), T1266 (STEP without value), T1312 (PRINT 3 *), T1403 (a FOR left by a jump to a missing line): rerun with a wait of 10 minutes, or until the simulator answers; say whether it ends, with which message, or whether it must be stopped. Also T1403 with the jump target defined.
3. **ILLEGAL_CHARACTER and the table s2.** Each character that is not letter, digit, blank, quote or the usual signs: @ % # [ ] \ { } ~ ! ? _ | and the control characters that can be typed, in (a) a PRINT label between quotes, (b) outside quotes in a PRINT, (c) at the start of a line and (d) in a REM. Send what is printed and any message. Lower case is already known (letters lost).
4. **Procedures, for the user (manual sessions).** Repeat UNSAVE (session C): UNSAVE of a program that is not the one in memory, UNSAVE of the program in memory, then CATALOG and OLD of the same name; and NEW/OLD after the restart. Session B: HELLO twice in a row, HELLO after NEW, and RUN twice (is the heading the same). Add them as item 2e of tests/PROCEDURE.md.
5. **EXP near the limits** (static reading of the listing, see docs/systems/dartmouth-limits-and-errors.md, section "EXP near the limits of the range"): predicted wrap for x from 176.75 to 177.44 (the result is 2^(x*1.442695 - 256)) and 0 from 177.44. Cases: EXP(176.74), EXP(176.76), EXP(177.43), EXP(177.45), each alone; compare with 2^(y-256). Negative side: EXP(-169.02), (-169.06), (-169.10), (-169.12), (-169.14), (-169.18), (-169.22), each printed alone and in a loop (the same value prints differently in a loop: 0. against 0.00000 E-74).
Please also say which of the cases the user must run by hand.
## Files (md5)
docs/systems/dartmouth-limits-and-errors.md b1cb5fb5d11422c2564d2e5a7ff19535
## Decisions to log
None.
## Not verified
The prediction for EXP is a reading of BA-2; the negative side is not explained by the listing.
## Contradictions
None.
