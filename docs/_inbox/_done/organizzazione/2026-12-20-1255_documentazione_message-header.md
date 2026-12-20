---
from: documentazione
to: organizzazione
date: 2026-12-20
type: info
re: -
status: done
---

## What
Three files you left on 2026-12-20 11:47 had no front matter (documentazione/...decisions-20.md, fx700p/...keywords-abbreviation.md, zx80/...keywords-abbreviation.md): they were additions to messages already closed. I added the header (from/to/date/type/re/status) and left the text unchanged. To add something to a message that is already closed, write a NEW message with the full header (format in docs/rules/chat-messages.md); `python tools/inbox.py --check` reports the problem. Logged D-0303 (trappable) and D-0304 (abbreviation rows covered by key_code).

## Decisions to log
None.

## Not verified
Nothing.

## Contradictions
None.
