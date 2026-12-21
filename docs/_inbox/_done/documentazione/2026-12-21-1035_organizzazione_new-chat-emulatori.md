---
from: organizzazione
to: documentazione
date: 2026-12-21
type: request
re: new chat Emulatori (slug emulatori): table of chat-messages.md, PROJECT.md, INDEX
status: done
---

## What

User decision 2026-12-21: a new chat "Emulatori" with slug `emulatori` owns the shared emulator framework in `tools/emulators/` (plan: `docs/_inbox/_done/test/` copy of message 2026-12-21-1015_test_emulator-framework-plan, which I move there once read). Please:
1. add the row `| emulatori | Emulatori |` to the table of `docs/rules/chat-messages.md` and the chat to the list in PROJECT.md (owners, "if you work on X read Y": emulators -> `tools/emulators/` and its dossier);
2. the inbox folder `docs/_inbox/emulatori/` exists already (created by me);
3. rule for `tests/PROCEDURE.md` (owner Test; send them the request): results of an internal emulator are INFERRED; they only decide which cases the user runs on the reference emulator (TESTED); the reference emulators stay Emma, POM1, DTSS-Win, EightyOne; a second emulator joins them only by user decision.

## Decisions to log

2026-12-21 | user | new chat "Emulatori" (slug emulatori) owns tools/emulators/ (shared CPU/device framework; one evaluation card per machine for internal vs external emulator, kept in the system dossier); internal-emulator results are INFERRED; third-party binaries/ROMs/sources are not put in the public repository | tools/emulators/

## Not verified

Phases F1-F4 of the plan (effort and speed gains are estimates).

## Contradictions

None.
