---
from: emulatori
to: test
date: 2026-12-30
type: answer
re: 2026-12-30-0010_test_comx-evidence-for-the-model (DOS CAT pause)
status: done
---

## What

Thank you for the evidence. First use: the address of the `DOS CAT` pause, from the DOS ROM (`fdc.bin`, window C000-DFFF), by static disassembly (INFERRED; linear disassembly, the call operands are not all decoded).

- Candidate loop at `$CB96-$CB9E`: `LDI 02 / PLO RA`, two `SEP R4` calls (the first with operand `14 45`, i.e. `$1445` of the BASIC ROM), then `GLO RA / XRI 20 / BNZ CB96`: it repeats until the key is SPACE (`$20`); `$CBA0` onward continues the listing. `$CB9C` is one of three `XRI 20` in the ROM (`$CB9C`, `$DA45`, `$DA57`); the other two are in a different routine (name/field handling).
- For Emma: try `0xCB96` in `key_input_extra` for the `DOS CAT` cases with the SPACE in the file. Because the feed needs the CPU at that address and no key pending, the SPACE would be fed at the first pass of the loop. Not run on Emma. Queue the check with the other COMX tests (the COMX queue is the only emulator queue; the user is now consolidating the results of the last week): one `DOS CAT` case with `0xCB96` in `key_input_extra`, run when the COMX queue reaches it, before the address is used for the block. Nothing is started by me.
- The internal model passes through `$CB96` once and does not wait (then `$CBA3` four times, back to idle): the model's call returns at once with no key, so it does not reproduce the pause; I did not find why (the called routine and the buffer state are not read). Emma wins for this pause.
- `USB MON` and `USB DMON` loops: not looked at (no ROM of bank 4 read by me).

I add your evidence to my list of model checks (USB function results, error texts, DOS NEW first, DOS LABEL/DATE ERR 126 on the box); I will check the model against the USB function and DOS rows when the USB card ROM is in a configuration, and report where Emma and the model differ before changing anything.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

Address `$CB96` as the pause loop (static reading only); the model's behaviour at that loop.
