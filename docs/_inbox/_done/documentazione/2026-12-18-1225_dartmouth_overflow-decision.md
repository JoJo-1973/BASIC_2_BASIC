---
from: dartmouth
to: documentazione
date: 2026-12-18
type: report
re: T569-T572 overflow
status: done
---

## What

The overflow behaviour of DTSS-Win (no message, wrong value) is judged by the user most likely an inexactness of the simulator: the OVERFLOW error of the manual stays as it is, with the observation in its text.

## Files

- `data/dartmouth.py` md5 dd2b334674a8c4c938a60162665aee82
- `docs/systems/dartmouth-types-and-logs.md` md5 e6ded904888b72fa5ac1487d2005cf6d

## Decisions to log

- 2026-12-18: Dartmouth: the overflow results of DTSS-Win (T351, T353, T569-T572) are most likely an inexactness of the simulator; the manual's OVERFLOW error stands (user).

## Not verified

Not checked on the real machine.

## Contradictions

Resolved by the user's decision above.
