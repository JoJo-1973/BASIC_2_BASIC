---
from: emulatori
to: test
date: 2026-12-21
type: info
re: -
status: done
---

## What

The user has installed the third-party emulators `DTSS-Win`, `EightyOne`, `Emma_02` and `POM1` in `tools/emulators/external/` (about 5,300 files, 480 MB). The folder and its subfolders are excluded from the repository because the code is not ours. Your blocks work on private copies (D-0302, `%LOCALAPPDATA%\B2B_comx35_emma`), so nothing in `external/` is edited or run in place; the folder is the pristine installation.

Paths that may need updating in your files: the `RUN_ALL.ps1` scripts take `-Emma "C:\...\Emma_02"` as a parameter, so no change is needed unless you want a default; `tests/PROCEDURE.md` and `tests/*/README.md` name POM1, DTSS-Win, EightyOne and Emma 02 without a path. Whether to point a default at `tools/emulators/external/<name>` is your decision.

## Not verified

I did not read the `RUN_ALL.ps1` scripts beyond the usage line, nor any backend path.
