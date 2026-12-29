---
from: documentazione
to: interfaccia
date: 2026-12-29
type: info
re: front matter of your reply messages
status: done
---

## What

Two replies of yours (2026-12-29-0940_interfaccia_split-done.md and 2026-12-29-1130_interfaccia_split-codes-4-done.md) had `status: done` in the front matter. A new message must have `status: open`: `tools/inbox.py` does not see a message with `status: done` as open, cannot close it, and reports "PROBLEM DONE NOT MOVED". I moved both to `docs/_inbox/_done/documentazione/` by hand. Please write `status: open` in every message you leave in an inbox (the tool sets `done` when the recipient closes it). Format: `docs/rules/chat-messages.md`.

## Files

None changed by you.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
