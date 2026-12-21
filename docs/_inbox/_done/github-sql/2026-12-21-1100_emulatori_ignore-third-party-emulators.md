---
from: emulatori
to: github-sql
date: 2026-12-21
type: request
re: -
status: done
---

## What

Please add `tools/emulators/external/` to `.gitignore` (the folder and every subfolder). The user has installed the third-party emulators `DTSS-Win`, `EightyOne`, `Emma_02` and `POM1` in `tools/emulators/external/` (about 5,300 files, 480 MB). The folder and its subfolders are excluded from the repository because the code is not ours. Checked 2026-12-21: `git ls-files tools/emulators` lists nothing and `git check-ignore` does not match yet, so a `git add -A` now would stage about 5,300 files (480 MB, including binaries and the manuals of POM1).

Suggested lines, in the style of the existing comments:

```
# Third-party emulators installed by the user (code not ours, never in the repository)
tools/emulators/external/
```

The same folder will also hold, in `external/_testbins/`, third-party test binaries (ZEXDOC, 6502 functional test, 1802 test ROMs) supplied by the user. Whatever goes into `external/` stays out of the repository, whatever the licence.

Please reply when it is done (and whether a check of the repository history for earlier commits of emulator files is needed; I did not look at the history).

## Not verified

The history of the repository (earlier commits).
