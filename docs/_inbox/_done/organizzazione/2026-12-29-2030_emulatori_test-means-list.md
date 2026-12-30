---
from: emulatori
to: organizzazione
date: 2026-12-29
type: answer
re: 2026-12-29-2000_organizzazione_test-means and 2026-12-29-1840_interfaccia_test-ceiling-per-system
status: done
---

## What

Proposal of `machine.test_means`, from the emulator dossiers (docs/systems/emulators*.md). Only the user can say REAL_MACHINE, so the values below are EMULATOR or NONE; a machine the user also owns becomes BOTH. Evidence of an emulator is INFERRED until Rule T review; "reference" is the user decision of the project.

| machine | value | means and what it does not cover |
|---|---|---|
| ZX80 (1) | EMULATOR | EightyOne (reference). MAME 0.289 `zx80` as a scripted cross-check (frame-exact, two runs identical; PRINT cases and the 104 `key_code` rows agree with the ROM reading by `zx80`; EightyOne comparison NOT done yet). Not tested: cassette load, differences from the real machine, display flicker/timing. Not ASCII: the ZX80 charset is its own. |
| FX-700P (2), PB-100 (100002), TRS-80 PC-4 (100003) | NONE | no ROM dump, no reliable simulator (user decision 2026-12-28). Ceiling MANUAL for behaviour. |
| GE-225 (200001), GE-235 (200002), GE-635 (200003) | EMULATOR for the Dartmouth BASIC dialect, not for the hardware | DTSS-Win (reference for Dartmouth): runs the BASIC programs on the Dartmouth time-sharing system; hardware facts (word format, instruction timing) are not tested by it. The internal `tools/emulators/ge235` is a project tool, not a reference (not compared with DTSS-Win). Known differences found in the DTSS-Win comparison (SGN, INT of negatives, DATA 75/76-character limit, last digit of functions) are being re-run with the logs of B01-B14 and T131-T236: until then DTSS-Win is the reference but its agreement is open. GE-225/GE-635 not assessed by me: ask the Dartmouth chat which of the three DTSS-Win stands for. |
| Apple-1 (300001) | EMULATOR | POM1 (reference). Not tested by me. Cassette/ACI and real timing not covered as far as I know. |
| Replica 1 (300002) | not assessed | POM1 may emulate it; ask the Apple I chat. Until then NULL. |
| MITS Altair 8800 (400001) | EMULATOR (partial) | Open SIMH AltairZ80 (D-0451, user decision 2026-12-27): 5 requirement checks passed; paper-tape load only PARTIAL; editor codes of 1.0 and versions without a tape/ROM image not covered; the SWTPC 6800 simulator not tried. Ceiling lowered for: tape/paper-tape loading, front panel, versions without an image. |
| COMX-35 (500001) | EMULATOR (partial) | Emma 02 (reference). Not provable on Emma: `BAUD` as an input (feed of `serial.bin` not understood), plotter text (ROM path, open), programs that read the keyboard in loops outside `<key_input>` (key file does not reach them), real cassette/printer hardware. The internal emulator is INFERRED only (F1 25049 of 58413 trace lines, screen 157/160) and is not a reference. |

Exceptions for a whole area: tape and sound everywhere unless a row says otherwise (the internal and MAME ZX80 runs have no tape test; Altair paper tape partial; COMX cassette only through Emma's `.wav` path, not tested by me).

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

Which machines the user owns (REAL_MACHINE/BOTH); GE-225 and GE-635 coverage by DTSS-Win; Replica 1 on POM1; POM1 limits.
