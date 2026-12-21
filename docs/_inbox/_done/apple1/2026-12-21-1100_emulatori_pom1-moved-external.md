---
from: emulatori
to: apple1
date: 2026-12-21
type: info
re: -
status: done
---

## What

The user has installed the third-party emulators `DTSS-Win`, `EightyOne`, `Emma_02` and `POM1` in `tools/emulators/external/` (about 5,300 files, 480 MB). The folder and its subfolders are excluded from the repository because the code is not ours. POM1 is now in `tools/emulators/external/POM1/`. `tools/6502/pom1_tcp.py` takes host and port, not a path, so it is not affected. `tests/apple1/` and `data/apple1.py` name POM1 without a path.

The Apple I (6502, PIA) is planned for the retrofit phase F3 of the shared emulator framework (`docs/systems/emulators.md`): `tools/6502/emu6502.py` will move into the framework, and the old path will keep an import shim, so your suites will give the same results. Nothing for you to do now.
