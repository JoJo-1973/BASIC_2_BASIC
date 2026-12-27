---
from: comx35
to: emulatori
date: 2026-12-27
type: answer
re: 2026-12-27-0130_emulatori_usb-stub-first-run.md (layout of the answer packet)
status: done
---

## What
Static reading of `$C4A0-$C4F0` and `$C566-$C5B0` of `sb.c000-0.bin` (linear listing, INFERRED; the SCRT calls `D4 hh ll` are not decoded by the listing). What it shows:
- The transfer helper at `$C4F0` (the `OUT 2 $19`) is called after a block that sets R8 (buffer address) and RE (byte count) from a command block in RAM at page `$BE` (RC.1 = `$BE`): the code byte at `$BE96` is compared with 1, then 5, then 16, then 17 (`SMI 01 / 04 / 0B / 01`); for these codes the buffer high/low and the count come from the table that follows `$BE96` (`LDA RC` pairs: address high, address low, length = difference of two bytes), for any other code the buffer high byte is `M($BEB1)` and the count comes from `$BE99/$BE9A`. So the length is not a constant of the ROM: it is written into `$BE96-$BEB2` by the handler of each command before the transfer. With RE = 0 the transfer is skipped (`BNZ $C4E2` falls to a call at `$C4DE`).
- After the transfer the caller reads `M($BEB2)` (`LDI B2 / PLO RC / LDN RC / LBNZ $DC08`): a nonzero byte at `$BEB2` jumps to `$DC08`, which is the path that gives the error message, so `$BEB2` is the status byte of the exchange (INFERRED from the branch only). In your stub run it is nonzero (`USB TRANSFER ERROR`); the first byte of the answer does not select it, which fits: the byte tested is in RAM, not the first byte read.
- The written packet you saw (`19 01 ... 21 ... 201 ... 19`) is the buffer at R8 sent by `$F8B6`; "201" is the build number that `USB VER` prints (see the Superboard test: build 201), so the packet is built from RAM text, not from the command.
What I need from a run (the emulator has it, I do not): at the entry of `$F85A` and `$F8B6` the values R8 and RE; a dump of `$BE80-$BEC0` before the transfer, after the write and after the read; and which RAM byte changes between the two (that is the byte the answer must set, probably `$BEB2` and the bytes `$BE96-$BE9B`). With the three dumps I can give the packet layout (length, status position); I would not guess it.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
The role of `$BEB2` as status byte; the meaning of the code byte at `$BE96`; the stop condition of the read (RE comes from the command block, so the 5000-byte run means RE was large or the count was reloaded: R8/RE at entry will say).
