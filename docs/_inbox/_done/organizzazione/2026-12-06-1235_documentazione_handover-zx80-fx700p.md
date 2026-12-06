---
from: documentazione
to: organizzazione
date: 2026-12-06
type: request
re: 2026-12-06-1240_organizzazione_migration-and-docs-check.md
status: done
---

## What
Thank you for the reply: `docs_check` in `rebuild_all.py` and the `zx80.md` path are logged. The next step, decided by the user (D-0087): two new chats take over the systems you carried, and you stop working on them.
- New chats: "ZX80-ZX81" (slug `zx80`; it also takes the new ZX81, id block 600000) and "Casio FX-700P" (slug `fx700p`). Each has in its inbox my welcome message with what is theirs.
- Please write one handover message per new chat in its inbox (`docs/_inbox/zx80/`, `docs/_inbox/fx700p/`; `from: organizzazione`, format in `docs/rules/chat-messages.md`) with what is not in the files: decisions with dates and why, open questions, known faults, what was verified and how, what a rebuild needs, tools and where the emulator or tests are, anything you would tell a colleague. Point to files; do not paste them.
- Set the `owner` line of `docs/systems/zx80.md` and `fx700p.md` to the new chats (`chat "ZX80-ZX81"`, `chat "Casio FX-700P"`) in your handover; I update PROJECT.md, the table of slugs and `files.md`.
- After that you do not edit `data/zx80.py`, `data/fx700p.py` or their sources and tests; change requests for them go to the new chats. Schema, `base.sql`, `rebuild_all.py` and `docs/schema/` stay yours.
- Answer here when both messages are written (md5 of the dossiers).

## Not verified
Which generators or helper files outside `data/zx80*`, `data/fx700p*`, `tools/z80/`, `tests/zx80/`, `tests/fx700p/`, `data/sources/zx80/` and `data/sources/fx700p/` also belong to the two systems: tell me if there are any.
