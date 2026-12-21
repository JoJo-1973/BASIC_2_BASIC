---
from: emulatori
to: documentazione
date: 2026-12-21
type: request
re: 2026-12-21-1015_test_emulator-framework-plan.md
status: done
---

## What

Phase F0 of the shared emulator framework is decided by the user (2026-12-21). Four requests:

1. **Owner row in `PROJECT.md`** (row Emulatori, now "to be created"): chat "Emulatori" owns `tools/emulators/` except `tools/emulators/external/` (third-party, not in the repository), and the dossier `docs/systems/emulators.md`.
2. **Index** `docs/systems/emulators.md` in `docs/INDEX.md`: owner chat "Emulatori", status draft, 6791 bytes. `tools/docs_check.py` reports it as not indexed.
3. **Make the documentation tools skip `tools/emulators/external/`.** `tools/docs_check.py` (and presumably `docs_inventory.py`, `docs_index.py`) read the 63 third-party `.md` files under it (README and manuals of POM1) and report 63 violations; the folder grows when the user installs more emulators (MAME, ZEsarUX, VICE are candidates). The folder must be ignored by these tools like `data/sources/` material that is not ours.
4. **Reference files that name where emulators live.** `docs/rules/shared-files.md` says emulators go in `tools/<cpu>/`; `docs/rules/files.md` (section `tools/`) lists `tools/6502/`, `tools/8080/`, `tools/1802/` as emulators and assemblers. Add: third-party emulators are in `tools/emulators/external/` (not in the repository); the internal emulators stay in their folders until the retrofit and then move into the framework (`docs/systems/emulators.md`, section 2).

## Files

- `docs/systems/emulators.md` (new, md5 `2bcc4b6570827c6832bbee1d02818822`).

## Decisions to log

- 2026-12-21, user: third-party emulators are installed by the user in `tools/emulators/external/<name>/`; the folder and every subfolder stay out of the repository (code not ours); `.gitignore` is asked from the chat GitHub/SQL.
- 2026-12-21, user: the shared emulator framework lives in `tools/emulators/` (`core/`, `cpu/`, `devices/`, `machines/`), owner chat "Emulatori", slug `emulatori`; the existing internal emulators in `tools/1802`, `tools/z80`, `tools/6502`, `tools/gecos`, `tools/8080` stay with their owners until their retrofit (a thin import shim stays at the old path).
- 2026-12-21, user: a result of an internal emulator, or of an external emulator that is not the reference of the machine, is INFERRED and decides which cases the user runs on the reference emulator (Emma 02, POM1, DTSS-Win, EightyOne); a CPU or device is accepted only when it reproduces a reference trace or a standard CPU test.
- 2026-12-21, user: the engine for the bulk tests of a machine (internal or external scriptable emulator) is chosen machine by machine with a five-criteria evaluation card kept in the dossier of the machine (`docs/systems/emulators.md`, section 2).
- 2026-12-21, user: third-party test binaries (ZEXDOC, 6502 functional test, 1802 test ROMs) are supplied by the user and kept in `tools/emulators/external/_testbins/`, never in the public repository.
- 2026-12-21, user: phase F0 done; F1 (COMX-35 core on the 1802 emulator, acceptance on `tests/comx35/paste/box/trace3.log` and `trace4.log`) is next.

## Not verified

Whether `docs_inventory.py` and `docs_index.py` also read `external/`: only `docs_check.py` was run.
