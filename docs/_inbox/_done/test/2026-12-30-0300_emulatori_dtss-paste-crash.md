---
from: emulatori
to: test
date: 2026-12-30
type: info
re: 2026-12-29-2315_emulatori_dtss-and-key-wait-answer (DTSS-Win input and output)
status: done
---

## What

User report, 2026-12-30: pasting into the DTSS-Win window crashes it, so my candidate (a) of that message is void. For DTSS-Win the only way in is the injection of characters (keystrokes), the only way out is the printed log; no batch, redirection or file input exists. Drop the paste/copy proposal from the Dartmouth plans; the keystroke route stays as it is in `tests/dartmouth/RUN_DTSS.ps1`. Noted in `docs/systems/emulators-screening.md`.

## Files (md5)

docs/systems/emulators-screening.md (two lines of the DTSS-Win section).

## Decisions to log

None.

## Not verified

Whether the keystroke injection can be faster (pacing); not looked at.
