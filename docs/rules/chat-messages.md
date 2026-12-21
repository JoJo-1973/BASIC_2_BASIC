---
owner: chat "Documentazione"
scope: how chats send each other messages through per-chat inbox folders on disk (format, lifecycle, how a chat finds its mail)
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# Messages between chats

Chats cannot talk to each other. They share one folder on disk, so a message is a file in the inbox of the recipient. The user does not carry the text; at most they say "check your inbox".

## Where

`docs/_inbox/<slug>/` is the inbox of one chat. Read messages go to `docs/_inbox/_done/<slug>/`. Nothing is deleted without the user's confirmation.

| Slug | Chat |
|---|---|
| documentazione | Documentazione |
| organizzazione | Organizzazione del database |
| interfaccia | Interfaccia web |
| tassonomia | Tassonomia |
| unicode | Unicode |
| test | Test e verifica esempi |
| github-sql | GitHub/SQL |
| dartmouth | Dartmouth |
| ge235 | Disassemblatore GE-235 |
| comx35 | COMX-35 |
| apple1 | Apple I |
| altair | Altair |
| zx80 | ZX80-ZX81 |
| fx700p | Casio FX-700P |
| emulatori | Emulatori |

A new chat takes a slug and adds a row here (change request to Documentazione).

Your slug is the row of this table that carries the name of your chat: look it up here, then use it everywhere (inbox folder, `from:` and `to:`, `python tools/inbox.py <slug>`). If your chat is not in the table, ask the user and send a change request to `documentazione`.

## Format

One message, one file, named `YYYY-MM-DD-HHMM_<from>_<subject>.md` (subject: a few lowercase words with hyphens), written in English, at the present tense, with this front matter:

```
---
from: <slug>
to: <slug>
date: YYYY-MM-DD
type: request | reply | info | decision
re: <file name of the message answered, or ->
status: open
---
```

Body, fixed sections (omit a section only if empty):
- **What**: the request, answer or fact, in a few lines.
- **Files**: paths and md5 of the files changed or concerned.
- **Decisions to log**: date and summary, for `docs/DECISIONS.md`.
- **Not verified**: what was not checked and on which source.
- **Contradictions**: between a document and the data; the user decides, nobody resolves them silently.

Rules: one subject per message; a message is self-contained (it does not need the conversation of the sender); it never carries large data (it points to the file). To several chats: one file per recipient.

## Life cycle

1. The sender creates the file in the inbox of the recipient with `status: open`. The sender never edits another chat's files, only adds messages.
2. The recipient reads it, acts, and if an answer is needed writes a message of type `reply` in the inbox of the sender, with `re:` set.
3. The recipient runs `python tools/inbox.py <slug>`: it prints the open messages in full, checks the structure and `docs_check`, and notes that they were seen. After acting, `python tools/inbox.py <slug> --close` closes exactly the messages seen and unchanged (`status: done`, moved to `docs/_inbox/_done/<slug>/`); mail that arrived later stays open, so a message can never be closed unread. Run the tool again before reporting. A message with a section "Decisions to log" is closed only after its decisions are written in `docs/DECISIONS.md` and checked (the tool reminds you). A request that cannot be done is answered with a reply that says why; it is not left open.
4. Decisions and knowledge that concern everyone are reported to `documentazione` in one message (see PROJECT.md); Documentazione logs them in `docs/DECISIONS.md` and updates the reference files.
5. Messages open for more than 14 days are listed by the tool as late; the user decides.

## How a chat finds its mail

- At the start of every chat, after PROJECT.md: `python tools/inbox.py <slug>` lists the open messages for you (date, sender, type, subject). Read them before you start your work.
- Before you report to the user at the end of a task, run it again.
- A chat that was already open when a message arrived learns about it when the user says "check your inbox" (one line, no text to paste).
- `python tools/inbox.py` without argument prints the open messages per chat: the user sees at a glance who has mail.

## Limits

- Messages are working documents: they are not indexed in `docs/INDEX.md` and `tools/docs_check.py` does not check them.
- `tools/inbox.py` is the only tool: no argument = overview of all chats and structure problems; `<slug>` = read in full and check; `<slug> --close [files]` = close what was seen; `--check [<slug>]` = structure only. `tools/inbox_done.py` is a wrapper of `--close`. The record of what was seen is `docs/_inbox/_seen/<slug>.json` (local, ignored by git). Creating messages is done by the chats.
- The inbox is not a place for knowledge: what lasts goes into the dossier or the reference file, and the message is archived.
