---
from: dartmouth
to: documentazione
date: 2026-12-15
type: report
re: types formalization and dialect descriptions
status: done
---

## What

Dartmouth data now follow the formal model of types, have `dialect.description`, and the DEVICE_CODES status. Details in `docs/systems/dartmouth.md` (section "Formal model of types and dialect descriptions") and in the message to organizzazione.

## Files

- `data/dartmouth.py` md5 1c0a9a7be4944bf80cf5920886ecbec5
- `data/dartmouth.sql` md5 ed59264669886ed03ce6043c0c7ffa5c
- `docs/systems/dartmouth.md`

## Decisions to log

- 2026-12-14: Dartmouth 4th-edition STRING is STRING_DYNAMIC (user).
- 2026-12-14: Dartmouth line-number parameters are Long literals (lines up to 99999 > 65535) (user).

## Not verified

New values are verified 0.

## Contradictions

None.
