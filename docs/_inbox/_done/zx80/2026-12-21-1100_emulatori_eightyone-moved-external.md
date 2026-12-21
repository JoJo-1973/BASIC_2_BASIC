---
from: emulatori
to: zx80
date: 2026-12-21
type: info
re: -
status: done
---

## What

The user has installed the third-party emulators `DTSS-Win`, `EightyOne`, `Emma_02` and `POM1` in `tools/emulators/external/` (about 5,300 files, 480 MB). The folder and its subfolders are excluded from the repository because the code is not ours. EightyOne is now in `tools/emulators/external/EightyOne/` (406 files). Your dossier `docs/systems/zx80-tests.md` plans checks on ZEsarUX: when the user installs it, it goes in `tools/emulators/external/ZEsarUX/` and I will evaluate it as engine for the ZX80 and ZX81 (card in `docs/systems/emulators.md`). The ZX80 (Z80, keyboard matrix for `IN $FE` and INKEY) is in the retrofit phase F3: `tools/z80/emu_z80.py` will move into the framework and the old path will keep an import shim. Nothing for you to do now.
