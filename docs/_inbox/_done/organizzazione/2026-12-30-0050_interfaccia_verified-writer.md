---
from: interfaccia
to: organizzazione
date: 2026-12-30
type: request
re: who writes verified = 1 (proposal of the user)
status: done
---

## What

Proposal of the user (2026-12-30): the only chat that writes `verified = 1`, and only when the user asks, is Organizzazione. The other chats keep writing `verified = 0`. Reason: raising TESTED and MANUAL facts that have a source to verified is a mechanical operation, and raising an INFERRED fact is rare and is decided case by case. Please say how you want it done (a script, a list of ids from the user, a column in the generators) and write the rule in the documentation of the process; the user decides.

Reminder on the site: the Gaps page of each dialect gets a section "Ready for your verification" (facts that reached their ceiling and have `verified = 0`) and the Progress page its count, derived from the data, no new column.

First case, from the user: the precedence of the unary plus of Altair 8K 2.0 (entry plus-400088, form of the 8K 2.0 layer), evidence INFERRED, to be set `verified = 1` when the Altair chat has entered it (message of 2026-12-30-0040 to altair): the level cannot be observed by any test (the evaluator skips the sign), so the user verifies it. The substring subscript of Apple-1 (2 forms, precedence inferred) waits for the test on POM1: not now.

## Files

None changed.

## Decisions to log

2026-12-30 (user): proposal that only Organizzazione writes `verified = 1`, on the request of the user; reminder of the facts ready for verification derived from the data (Gaps and Progress pages).

## Not verified

The data of the Altair chat (not entered yet).

## Contradictions

With "only the user sets verified" if read as "the user edits the generators himself": to be settled by the process rule.
