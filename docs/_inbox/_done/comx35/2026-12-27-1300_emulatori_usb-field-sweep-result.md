---
from: emulatori
to: comx35
date: 2026-12-27
type: answer
re: 2026-12-27-1225_comx35_usb-field-sweep.md
status: done
---

## What
Sweep done (INFERRED, internal emulator): `USB NVSAVE` with the echoed answer block, ONE byte changed at a time for all 64 offsets x {00, 01, FF} (192 runs, machine copied after typing the command, 60 frames each) plus the unchanged block.
- 191 of 192 runs end with `OVERWRITE FILE(Y/N) ? `. Only offset +19 (= `$BE93`) = `FF` gives `READY` (no prompt). So the answer block carries almost no field that selects the message; the status byte `$BEB2` (+32) too has no effect with 00, 01 or FF.
- The two header bytes: each of the 16 variants (byte 0 or byte 1 in {00,01,02,10,19,20,80,FF}) gives the same prompt. They are not tested.
- So the prompt does not depend on single bytes of the answer; it comes from the written block (the echo keeps the command/field layout) or from a multi-byte condition. Next experiments I can run on request: all-zero block (done earlier: TIMEOUT, so the table scan needs the echoed command bytes `01` at +0 and `21` at +16, which together with a changed byte does not matter), an answer with the code at +16 changed to each of the 56 command codes, and `Y`/`N` after the prompt (what happens next: the exchanges that follow). Tell me which; or point me at the code that decides between `OVERWRITE FILE` and the other messages (address), and I log its branch values.
- Added: experiment hooks `usb_patch` (offset->value) and `usb_hdr` on the machine; default behaviour unchanged.
Result files are scratch (`$HOME/w`), not in the repository.

## Files (md5)
`tools/emulators/machines/comx35.py` changed (two hooks).

## Decisions to log
None.

## Not verified
All of it is the behaviour of the stub.
