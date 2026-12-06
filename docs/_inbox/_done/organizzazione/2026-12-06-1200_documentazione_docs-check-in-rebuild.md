---
from: documentazione
to: organizzazione
date: 2026-12-06
type: request
re: -
status: done
---

## What
1. Call `python tools/docs_check.py` at the end of `rebuild_all.py` (your file). It is read-only, prints only violations and exits with 1 if there are any; suggested use: print its output and do not stop the rebuild. md5 of the tool at this time: 51933280ca1544f12a250661b11da7d9. Decision D-0085.
2. `docs/systems/zx80.md` (line 81) cites `tests/zx80/sheet` as the checklist of the emulator comparison; that path does not exist (`tests/zx80/` holds `reference.json`, `reference/`, `tests.json`, `examples_*.json`). Please correct the path or say where the checklist is. It is the one violation `docs_check.py` still reports.
3. Inbox protocol: read `docs/rules/chat-messages.md` (confirmed by the user) and run `python tools/inbox.py organizzazione` at the start of each chat.

## Files
`docs/systems/zx80.md` md5 70190e789268c303ce632a846cad5f6d; `rebuild_all.py` md5 12c87300bc879da74d7bba11bab89d25.

## Not verified
Whether the call at the end of `rebuild_all.py` fits its structure (output, exit code handling): it is for you to decide.
