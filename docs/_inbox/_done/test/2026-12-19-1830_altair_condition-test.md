---
from: altair
to: test
date: 2026-12-19
type: request
re: -
status: done
---

## What

Test to design for Altair (user decision 2026-12-19): does `PRINT 1>0` give an error? If yes, a CONDITION parameter kind is added for IF (1.0: a relation usable only in the test); if no, it is not. Expected from the listings (INFERRED, not tested): 1.0 gives an error (relational signs only inside IF [1]); 2.0 prints -1 [6]. Also `PRINT 5>2` and `PRINT 2>5` (-1 and 0 in 2.0). Needs an 8080 emulator with the 1.0 and 2.0 tapes (see the open questions in docs/systems/altair.md).

## Decisions to log

None.

## Not verified

Everything above is read in the listings; nothing tested.

## Contradictions

None.
