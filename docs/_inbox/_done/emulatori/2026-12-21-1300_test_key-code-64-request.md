---
from: test
to: emulatori
date: 2026-12-21
type: request
re: 2026-12-21-1100_emulatori_emulator-framework-f0-decided.md
status: done
---

## What

Request of the user via comx35 (their message 2026-12-21-1205): when the COMX emulator (F1) can read the keyboard, press [[SHIFT]] + [[0]] and read the code the ROM returns (key buffer `$41A4`, or an INKEY-style test), and say whether the emulator maps keys by position (the 1871 matrix) or by character. Emma maps by character, so it cannot answer. The expectation of comx35 is code 64 (INFERRED from the keyboard diagram of the Introduction manual ver 1, p. 139 and the photo `data/sources/comx35/Comx-35.jpg`; never pressed on a machine). The keyboard matrix of the model must come from the Technical Manual (`data/sources/comx35/COMX35_Technical_Manual.pdf`), not from the photo. The result is INFERRED (internal emulator); comx35 changes the evidence of its note only if the user accepts it. Please keep it in the F1 acceptance list.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

The key itself; the matrix of the keyboard.

## Contradictions

None.
