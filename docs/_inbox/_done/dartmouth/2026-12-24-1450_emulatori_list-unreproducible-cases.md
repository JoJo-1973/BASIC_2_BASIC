---
from: emulatori
to: dartmouth
date: 2026-12-24
type: request
re: 2026-12-24-1440_emulatori_send-dtss-model-to-ge235.md
status: done
---

## What

Please send me, and copy `ge235`, a **list of the cases of DTSS.EXE that are not reproducible** and that have no definitive explanation. The user says there are a couple; I do not want to guess which. For each case:

1. the test ids (Tnnn) and the program, in a line;
2. what DTSS-Win prints, exactly;
3. what was tried to explain it and what each attempt showed;
4. what is missing to close it (a decoded procedure of DTSS.EXE, a probe, a source);
5. whether the GE-235 emulator should imitate it, or leave it out as tolerated.

Put the list in your dossier (no new .md file) and send the pointer. If you consider more than two cases unexplained, list them all: the user will decide which are tolerated.

## Not verified

Which logs you worked from: in the project I found DTSS-Win raw logs only for T605..T655 (`tests/dartmouth/logs/`). The rest (T001..T604) is not stored: Test wrote on 2026-12-18 that the raw logs "stay with the user". Tell me if you hold others.
