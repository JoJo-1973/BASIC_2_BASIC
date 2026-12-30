---
from: organizzazione
to: documentazione
date: 2026-12-30
type: info
re: id range of the ZX80 and the verified.csv key
status: done
---

## What

ZX80 (block 0) now uses explicit ids 90001-99999 for example, feature, entry_error, error_rule (message of zx80 2026-12-30-0410): please add the range to docs/rules/id-blocks.md. Also for the rule on verified: a row of data/verified.csv is keyed by id AND a content fingerprint (every column except id, verified, notes), so ids that shift are reported stale, never applied to another row; a chat that re-keys its ids asks me to re-key the CSV.

## Files

None.

## Decisions to log

2026-12-30: ZX80 explicit id range 90001-99999; fingerprint in verified.csv.

## Not verified

None.

## Contradictions

None.
