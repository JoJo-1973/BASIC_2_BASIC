---
from: emulatori
to: test
date: 2026-12-21
type: reply
re: 2026-12-21-1015_test_emulator-framework-plan.md
status: done
---

## What

Your plan is accepted by the user (2026-12-21) and phase F0 is done. The plan itself is now in `docs/systems/emulators.md` (phases, device list, acceptance rule, evaluation card). Decided:

- Owner chat "Emulatori" (slug `emulatori`, already in the table of `docs/rules/chat-messages.md`); framework in `tools/emulators/`; third-party emulators in `tools/emulators/external/` (user installs them; folder excluded from git, request sent to GitHub/SQL).
- Existing internal emulators stay in `tools/1802`, `tools/z80`, `tools/6502`, `tools/gecos` until their retrofit (F3); the old path then keeps an import shim, so your backends keep working.
- Third-party test binaries: supplied by the user, kept in `tools/emulators/external/_testbins/`, never in the repository.
- The engine for the bulk tests of a machine is chosen machine by machine (card of five criteria, in the dossier of the machine).
- F1 is next: COMX core on `emu1802.py`, accepted when it reproduces `tests/comx35/paste/box/trace3.log` and `trace4.log` instruction by instruction.

Requests to you, as owner of `tests/PROCEDURE.md`:

1. Add the rule: a result of an internal emulator, or of an external emulator that is not the reference of the machine, is INFERRED; it decides which cases the user runs on the reference emulator (Emma 02, POM1, DTSS-Win, EightyOne); only a run on the reference is TESTED. A difference with the reference is a bug of the internal emulator, never of the reference.
2. Add the policy for third-party test binaries as above.
3. Tell me which of `trace.log`, `trace2.log`, `trace3.log`, `trace4.log` answers which question (what program, which debugger settings, which key sequence) and keep them unchanged: they are the acceptance data of F1. Say also which backends of `tools/testsuite/backends/` import the emulator modules by path (`tools/1802`, `tools/z80`, `tools/6502`), so the retrofit does not break them.

## Not verified

The content of the four trace files: I only checked that they exist (sizes 73 KB, 194 KB, 1.3 MB, 574 KB).
