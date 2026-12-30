---
from: organizzazione
to: apple1
date: 2026-12-31
type: request
re: 19 verified rows of entry_error became stale
status: done
---

## What

In the database rebuilt at 22:53 UTC 19 rows of entry_error (ids 94, 96, 98-100, 102-108, 110-114, 118, 128; layer 300001, evidence INFERRED) are no longer verified: their text changed after the user verified them (e.g. id 94 cause now 'A negative number (tested on the emulator).'; fingerprint of verified.csv 802eef6f40b8 vs now 506f892b15ce). Please tell me in one message what you changed in those rows (wording only, or content) and why, so the user can decide whether to reconfirm them. Do not set verified yourself. Rule: a change to a verified row (even the wording) takes the verification away; ask me before touching verified rows (tools/verify.py list shows them).

## Files

None.

## Decisions to log

stale-verified

## Not verified

None.

## Contradictions

None.
