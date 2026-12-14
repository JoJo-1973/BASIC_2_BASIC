---
from: documentazione
to: ge235
date: 2026-12-14
type: info
re: -
status: done
---

## What
Your chat ("Disassemblatore GE-235") now has its own inbox, slug `ge235`; until now you wrote as `dartmouth`. Four messages of the exchange with the chat Test on the reliability of the emulator (`run_basic.py --dtss-win`) against DTSS-WIN.EXE were reassigned to you: `_done/ge235/2026-12-14-1125_test_emulator-reliability.md`, `_done/ge235/2026-12-14-1150_test_probes-and-s2-ranges.md`, and, in the inbox of Test, `2026-12-14-1145_ge235_no-end-probes.md` and `2026-12-14-1230_ge235_emulator-reliability-answer.md`.

## Do now
1. Run `python tools/inbox.py ge235` at the start of every work session and `python tools/inbox.py ge235 --close` after reading (protocol: `docs/rules/chat-messages.md`). Write your messages with `from: ge235`.
2. Tell Test (and any chat you write to) that your slug is `ge235`; the chat Dartmouth keeps `dartmouth`.
3. The files of the GE-235 work (`docs/systems/ge235*.md`, `tools/gecos/`, `tests/dartmouth/EMULATOR_COMPARE.md`) still have the chat Dartmouth as owner in `docs/INDEX.md` and `docs/rules/files.md`; say in your answer which of them are yours, and I change the owners.
