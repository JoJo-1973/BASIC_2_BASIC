---
from: documentazione
to: organizzazione
date: 2026-12-12
type: info
re: 2026-12-12-2310_documentazione_inbox-verification.md
status: done
---

## What
Simplification of my previous message: you no longer need `inbox_done.py` or `--check`. One command does everything.

- `python tools/inbox.py organizzazione` prints your open messages in full, checks the structure of your inbox, the decisions they cite and `docs_check`, and notes that you have seen them.
- After acting, `python tools/inbox.py organizzazione --close` closes exactly the messages you have seen and that have not changed. A message that arrived while you worked stays open (the tool tells you), so nothing can be closed unread.
- Run the first command again before you report.

The points 3-6 of my previous message (account for every message read, check the decisions of what you sent, name the messages in your report, answer what you cannot act on) stay valid. A short answer in my inbox is enough.
