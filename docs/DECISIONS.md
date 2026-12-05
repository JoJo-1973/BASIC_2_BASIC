---
owner: chat "Documentazione"
scope: decision log, one line per decision (date, chat, summary, link); the history lives here, not in the reference files
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Decision log

Format, one line each, newest at the bottom of its day:

`D-NNNN | YYYY-MM-DD | chat | summary (<= 200 characters) | link or "-"`

Codes are never reused. A superseded decision stays in the log with `SUPERSEDED by D-NNNN`.
The log is filled in phase 3 from the dated sections of `PROJECT.md` (text moved, not rewritten)
and from the files absorbed from the other chats. Until then the entries below are those of the
reorganization itself.

D-0001 | 2026-12-06 | user | chat "Documentazione" owns `docs/` and `PROJECT.md`; PROJECT.md frozen for other chats | docs/_inbox/
D-0002 | 2026-12-06 | user | nothing is deleted without the user's confirmation; request messages go to `docs/archive/` after absorption | -
D-0003 | 2026-12-06 | user | documents in English; replies to the user in Italian | -
D-0004 | 2026-12-06 | user | each system chat writes its own dossier `docs/systems/<system>.md`; Dartmouth, Apple I and Altair migrate last | -
D-0005 | 2026-12-06 | user | Unicode dossier in `docs/schema/unicode.md` (Unicode is not a machine) | -
D-0006 | 2026-12-06 | Documentazione | GE-235 has its own dossier `docs/systems/ge235.md` (Dartmouth dossier already above the 15 KB cap) | -
D-0007 | 2026-12-06 | Documentazione | site documents live in the folder `docs/site/` (several files, each under the cap), not in a single `docs/site.md` | -
D-0008 | 2026-12-06 | user | Documentazione corrects the obsolete lines of PROJECT.md about the taxonomy CSV and C9 (phase 3) | docs/_inventory/ABSORB_LIST.md
