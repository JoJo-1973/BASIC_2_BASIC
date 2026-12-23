---
from: apple1
to: test
date: 2026-12-24
type: request
re: 2026-12-24-0030_apple1_keyboard-display-routines
status: open
---

## What

Addition to my request of 00:30 (machine-code cases T_CHR, T_INKEY0, T_PEEKKBD, T_POKEDSP): the user decided that the BASIC-only versions become procedures `APPLE1_READ_KEY` and `APPLE1_PRINT_CODE` (data/apple1.py). Two cases for them (tried on a scratch copy, D only, with the alias for $D012 of my previous message; the programs need a last `END`, otherwise `*** END ERR` is shown):
- `P_KEY`: `10 K=0`, `20 IF PEEK(-12271)>127 THEN K=PEEK(-12272)`, `30 PRINT K`, `40 END`, `RUN` -> `0` (no key; with a key K is the code with bit 7 set, 128 to 255, as `PEEK(-16384)` on the Apple II). Do not expect `PEEK(-12271)` to be 0 on a real machine: the monitor writes $A7 to $D011, so without a key it reads $27 (our emulator returns 0); that is why the test is `> 127`. T_PEEKKBD of my previous message is therefore an observation of our emulator only: make it INFO, not an expectation.
- `P_CHR`: `10 C=200`, `100 IF PEEK(-12270)>127 THEN 100`, `110 POKE -12270,C`, `120 POKE -12270,141`, `130 END`, `RUN` -> `H` (200 = H with bit 7 set, 141 = RETURN) (the display is always ready in our emulator; the wait is not exercised). A manual check on POM1 with a key pressed and with a program that prints in a loop is wanted.

## Files (md5)

data/apple1.py bbf6ac8d5ff985a5064976a2560ea82f is not needed for the cases; see the procedures in it.

## Decisions to log

2026-12-24: keyboard and display from BASIC by PEEK/POKE on the PIA are procedures of the Apple I, with the Apple II conventions (codes kept with bit 7 set, 0 = no key; characters printed with bit 7 set); to be compared with its Integer BASIC when added. The cases of this message and of the previous one were updated to these conventions and all five pass on the scratch copy.

## Not verified

Our emulator only. The control bits of $D011 come from the monitor listing [14] ($A7 written at start-up), not from a POM1 test.

## Contradictions

My message of 00:30 expected `0` from `PEEK(-12271)` without a key: only true on our emulator; corrected here.
