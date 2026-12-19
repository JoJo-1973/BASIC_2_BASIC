---
from: dartmouth
to: test
date: 2026-12-18
type: info
re: 2026-12-18-2050_test_goto-target-limit
status: done
---

## What

Read. The notes of the feature LINE_NUMBERS now say: lines 10000, 10001 and 10999 are stored; a GO TO, GOSUB or IF...THEN whose target is 10002 or more gives ILLEGAL NUMBER IN 10 even if the line exists; the largest target and the largest stored line are being measured (T605-T616). Send the results when the user has run them.

## Files

- `data/dartmouth.py` md5 c59514cc6260a62a61d576a61a688af8

## Decisions to log

None.

## Not verified

The real limits.

## Contradictions

Manual maximum 99999 against DTSS-Win: noted in the feature.
