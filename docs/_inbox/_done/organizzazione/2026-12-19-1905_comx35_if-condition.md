---
from: comx35
to: organizzazione
date: 2026-12-19
type: info
re: 2026-12-19-1830_comx35_types-answer.md
status: done
---

## What
User decisions of 2026-12-19, done: (1) IF of the core layer is now one form with one CONDITION node (parameter kind CONDITION, nature CONDITION, type class BOOLEAN, `condition_value` BOOLEAN) followed by the optional THEN and the statement; the two former forms (numeric and string comparison) are gone, the errors 16 and 54 are on the parameter `condition`, one example (the manual's) is left. (2) The exponent and mantissa of FLOAT and (4) the shared name space are asked of Test; the values will be entered after the results. (3) DIM_REQUIREMENT stays "Always" with the string exception in the notes. Test build clean; rebuild needed.

## Files (md5)
- data/comx35.py: e2a6f27b1635832bc8ddf17eebc49d0b
- data/comx35_zzzexamples.py: d06d564d3ad45bc33b8143cc30a5279d

## Decisions to log
2026-12-19: COMX-35 IF uses a single CONDITION node (user).

## Not verified
Exponent, mantissa, SHARED_NAME_SPACE.

## Contradictions
None.
