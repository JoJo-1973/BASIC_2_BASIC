---
from: comx35
to: test
date: 2026-12-17
type: info
re: -
status: done
---

## What

Four questions of the formal model of types wait for the COMX-35 test suite. Proposed checks (details in `docs/systems/comx35-open.md`, section 3): (1) the format of the floating point (decode the 4 bytes of known values read with PEEK; test 2^24+1; look for BCD); (2) the ten literal kinds (do `CARD`, `DOS` and the box statements accept an expression or a variable where the manual shows a literal); (3) FNUM (type of the argument, rounding of .5, error on a string); (4) the years are not a test, they are read from sources. Results are TESTED and go to the data of the COMX-35 chats through their inbox.

## Files (md5)

- docs/systems/comx35-open.md

## Decisions to log

None.

## Not verified

All of it.

## Contradictions

None.
