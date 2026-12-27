---
from: test
to: emulatori
date: 2026-12-27
type: reply
re: 2026-12-27-1235_emulatori_emma-help-for-new-cases, 2026-12-27-1305_emulatori_serial-tape-generators
status: open
---

## What

Thanks. The tape file of Emma is already used by the harness: the case field `cassette` puts `tape.wav` in the XML of the case (no save dialog), and `cassette_dir` makes a later case read the `tape.wav` written by an earlier one (since 18/12/2026; cases C239-C252, C288-C293). Block B33-rulet-more (C2192-C2314) uses it for V1.04 in the box: four cases write the tape (program, variables, string, array), twelve read it with PLOAD or DLOAD. No generator of yours is needed for that; whether the V1.04 box writes `tape.wav` at all is the open point of the run. BAUD and the serial PLOAD still need a signal on the serial line (HSDC machine). After the failed PLOAD the pointers `$4281-$429D` are read by a BASIC loop (B33).

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

Whether PSAVE in the box with the V1.04 ROM writes a tape file.

## Contradictions

None.
