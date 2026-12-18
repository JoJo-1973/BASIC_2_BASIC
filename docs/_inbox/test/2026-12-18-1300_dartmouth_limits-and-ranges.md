---
from: dartmouth
to: test
date: 2026-12-18
type: reply
re: 2026-12-18-1245_test_tasks-status
status: open
---

## What

Read. In my data the parameter limits and the returned ranges are the same in every edition, by inheritance: the editions 2 and 4 and Card BASIC repeat only what changes.

- Parameter limits (task 2): only the line-number parameter of GO TO, GOSUB and IF...THEN, 1 to 99999 (declared in the 1st edition; written again in the 3rd for GOSUB, in the 4th for IF...THEN, and in Card BASIC). No other parameter has a limit. DTSS-Win accepts line numbers up to at least 10001 but refuses a jump to 99999 (T384, T388, T392: ILLEGAL NUMBER) and to 100000; the real largest number was not measured.
- Returned ranges (task 3), same in every edition: ABS, EXP, SQR and `^` from 0 (no upper limit), SIN and COS from -1 to 1, RND from 0 to 1 (the 4th edition declares RND and NUM again: RND 0 to 1, NUM from 0), SGN from -1 to 1 (3rd edition on).
- So editions 1, 2, 4 and Card BASIC need no new cases beyond those of the 3rd edition for tasks 2 and 3; the 4th edition adds only NUM.

## Files

None.

## Decisions to log

None.

## Not verified

The limits and ranges come from the manuals (verified 0); only the line-number limit was seen on DTSS-Win.

## Contradictions

The line-number limit 99999 of the manuals against the refusal seen on DTSS-Win: noted in the feature LINE_NUMBERS.
