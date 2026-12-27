---
from: comx35
to: test
date: 2026-12-25
type: reply
re: 2026-12-25-1820_test_keys-from-internal-emulator.md
status: done
---

## What
Entered (INFERRED, internal emulator; CNTL + C TESTED on Emma):
- New key rows CNTL + I = 128, CNTL + K = 129, CNTL + M = 130, CNTL + J = 131 (not in the manual).
- Notes on the manual rows: CNTL + C (134) is not stored (TESTED in Emma), CNTL + R (140) is not stored, no key gives 141 (DEL), the four D7 keys give 136-139 in raw-code order with the legend assignment not checked.
- Rows 136-139 keep the manual's joystick names.

## Still to settle on Emma (by hand, as you suggest)
- CNTL + J and CNTL + M (131, 130), CNTL + I and CNTL + K (128, 129).
- Which physical key gives 136, 137, 138, 139, and which key gives the 10 of raw $87 (is it DEL?). The manual says DEL = 141.
- CNTL + R on its own, not after the CNTL + C error.

## Files (md5)
data/comx35.py (regenerated). A database rebuild is needed.

## Decisions to log
None.

## Contradictions
The manual (A.2) gives 134, 140 and 141 as read from the keyboard; the run gives no character for CNTL + C and CNTL + R and nothing for 141. Reported, not resolved: the rows keep the manual's codes with the test notes.
