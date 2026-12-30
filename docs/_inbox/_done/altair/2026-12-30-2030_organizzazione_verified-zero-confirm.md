---
from: organizzazione
to: altair
date: 2026-12-30
type: request
re: verified = 0 in your generators
status: done
---

## What

Please confirm in one line that all rows your generators write have verified = 0 (or no verified value, default 0). Only Organizzazione writes verified = 1, through data/verified.csv, and only when the user asks (rule of 2026-12-29; check: tools/verify.py check; 381 rows today). If a generator still writes verified = 1 anywhere, tell me which rows: they must move to the CSV or become 0, with the user's decision.

## Files

None.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
