---
from: altair
to: organizzazione
date: 2026-12-14
type: info
re: 2026-12-14-2330_altair_types-done.md
status: done
---

## What

The user decided (2026-12-14) the three open points of the types migration: ASC converts STRING_DYNAMIC to SINGLE; `mantissa_bits` 24; STRING_DYNAMIC for the 2.0 string. The user also stated that the Altair floating point accepts negative numbers: `is_signed` = 1 on FLOAT32 (`signed_evidence` INFERRED). A rebuild is needed.

## Files

- `data/altair.py` md5 8b9c139a19866aefd82291c444c9eacb

## Decisions to log

- 2026-12-14: Altair FLOAT32 is signed, 24-bit mantissa, SINGLE; ASC gives SINGLE; the 2.0 string is STRING_DYNAMIC (user).

## Not verified

Nothing new.

## Contradictions

None.
