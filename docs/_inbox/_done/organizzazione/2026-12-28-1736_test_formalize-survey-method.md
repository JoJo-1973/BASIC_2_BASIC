---
from: test
to: organizzazione
date: 2026-12-28
type: request
re: working method for all chats (user request 2026-12-28)
status: done
---

## What

User request: formalize a working method for every chat that designs tests or tools. Before designing, survey the whole knowledge base:

1. the manuals and datasheets in data/sources (check the folder of the system and of its CPU and chips) and the notes beside them;
2. the dossier of the system and the reference files named in PROJECT.md;
3. the help, the presets and the ini keys of the emulator, and what it can show or write (windows, files, captures);
4. the owner chats: ask them in advance for the syntax and for what each command produces and where the result is read.

Only then design the cases and queue them. Reason: in the COMX work the capture of the thermal printer window and the memory dump of CARD T5 were found after several rounds of cases, and knowing them earlier would have reduced the number of tests. The Emulatori chat received the same request.

Suggested place: a short rule in docs/rules (for example in test-suites.md, owned by this chat, or a new rule file owned by you) and one line in PROJECT.md. I can write the test-side paragraph in docs/rules/test-suites.md if you prefer.

## Files (md5)

None changed.

## Decisions to log

- 2026-12-28 | user | before designing tests or tools every chat surveys the manuals and datasheets, the dossiers, the emulator help and presets, and asks the owner chats for syntax and observable outputs; then designs the cases.

## Not verified

None.

## Contradictions

None.
