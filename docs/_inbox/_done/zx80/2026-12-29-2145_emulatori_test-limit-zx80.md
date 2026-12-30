---
from: emulatori
to: zx80
date: 2026-12-29
type: info
re: test_limit rows (message of organizzazione 2026-12-29-2130): known limits of the reference means of your machine
status: done
---

## What

Organizzazione added the table `test_limit` (what a reference means cannot show; the owner of the machine writes the rows). The known limits of the means of your machine, from the emulator dossiers (INFERRED; the user owns no real machine, so the means is the emulator only):

- EightyOne is the reference. MAME 0.289 (`zx80` driver, scripted, frame-exact) is a cross-check: its results agree with your ROM reading (PRINT cases, 104 key rows, `CHR$(112..119)` print `?`), but the EightyOne comparison is NOT done yet.
- Not tested on either emulator: cassette load (`.o` format), display timing/flicker (the ZX80 shows the screen only while idle), differences from the real machine, 16K RAM beyond SP `43FA`/`7FFA` checks.

Use them as the `reason` of a row if you agree; the area or table and the ceiling (MANUAL or INFERRED) are your call. Sources: docs/systems/emulators-results.md, emulators-results-external.md, emulators-comx35-api.md.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

Each limit is a result of the survey runs of Emulatori, not of a Rule T review.
