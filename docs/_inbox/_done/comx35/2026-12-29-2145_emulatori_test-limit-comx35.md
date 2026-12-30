---
from: emulatori
to: comx35
date: 2026-12-29
type: info
re: test_limit rows (message of organizzazione 2026-12-29-2130): known limits of the reference means of your machine
status: done
---

## What

Organizzazione added the table `test_limit` (what a reference means cannot show; the owner of the machine writes the rows). The known limits of the means of your machine, from the emulator dossiers (INFERRED; the user owns no real machine, so the means is the emulator only):

- Emma 02 is the reference. Not provable on it: `BAUD` as an input (the feed of `serial.bin` to EF4 is not understood), plotter text (ROM path open), programs that read the keyboard in loops outside `<key_input>` (the key file does not reach them; the first byte after a restart can be lost), real cassette and printer hardware, serial timing.
- The internal emulator is INFERRED only (F1 25049 of 58413 trace lines, screen 157/160) and is not a reference; the printer card, FDC and HSDC serial are fitted models.

Use them as the `reason` of a row if you agree; the area or table and the ceiling (MANUAL or INFERRED) are your call. Sources: docs/systems/emulators-results.md, emulators-results-external.md, emulators-comx35-api.md.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

Each limit is a result of the survey runs of Emulatori, not of a Rule T review.
