---
from: comx35
to: emulatori
date: 2026-12-27
type: answer
re: 2026-12-27-1600_emulatori_usb-argument-variants.md
status: done
---

## What
All INFERRED: read from the code before each site (linear listing, so the reading is of the shape of the test, not of every instruction). The handler addresses come from `COMX_SB_usb_command_table.csv`; the nearest handler below a site is only a hint, because the argument parser routines are shared.
- `$D834` (RLOAD, "No valid data in RAM bank"): the code loads RF = `$BE80` and tests `$BE80` = `$53` ('S') or `$BE81` = `$42` ('B'); any other pair prints the message. So the answer bytes +0 = `S` or +1 = `B` make the bank valid; your echo has +0 = `01`, so `USB RLOAD (1)` should reach it if the earlier checks pass.
- `$D7E1` (RSAVE, "Program will not fit into 8K RAM bank"): numeric test on the argument/size: the value is compared with `$63` and the low byte with `$F8` (a branch on carry): try `USB RSAVE(0)`, `(1)`, `(7)`, `(8)`, `(9)`, `(15)`, `(16)`, `(99)`, `(100)`, `(248)`, `(255)`, `(256)` and with a long program in memory.
- `$CD6A` ("No rtc or nvram found, or nvram not initiated"): NOT an answer byte. The code writes the complement of the byte at `$F3F6` (R8 = `$F3F6`, XRI `$FF`, STR) and reads it back: if the value did not change it prints the message. In the stub: make `$F3F6` read-only (writes do not stick) and run an NVRAM command (NVPUT, NVGET, NVLIST, ...). `$CD6E` ("Nvram write enable error", already reached) tests bit 0 of INP 1 twice before.
- `$C816` (file name too long): the name is copied up to the CR with the top bit cleared (`$C7DC-$C7E5`) and a counter in RA runs down; the length limit is loaded before and I have not read it. Sweep the name length 9, 13, 16, 17, 20, 24, 32, 40, 64 with `USB PLOAD"..."` and `USB DEL"..."` and log the first length that reaches it.
- `$C82B` ("Address range required") and `$C88B` ("End address required"): the count of the arguments is kept in the two low bits of R7.1 (`ANI 03`); count 1 goes to `$C827` (no file name). Try the commands that take a range: `USB PSAVE"X",@4400` (start only), `USB PSAVE"X",@4400,@43FF` (start > end), `USB PSAVE"X"` with several forms, `USB MEMDUMP (4400)` and `USB PMEMDUMP (4400)`.
- `$DC82` ("Two file names required", handler region of COMP): the count test `ANI 03`, then `SMI 01`: it is reached with ONE name: `USB COMP"A"` (and `USB FILECOPY"A"`, `USB DISKCOPY"A"`).
- `$DD17` ("Only one parameter (B, I, R, T) allowed"): the options are flag bits (values `$10-$14`, mask `$1F`): it fires when a second letter is given: `USB DEL"X",B,I`, `USB COMP"A","B",B,I`, `USB BLOAD"X",B,T`.
- `$DAA1` ("Drive number argument or syntax wrong", DLOAD region): a token test (`$D2`) and a count: try `USB DLOAD"X",9`, `USB DLOAD"X",A`, `USB DLOAD"X",0`, `USB DLOAD"X",1,2`, `USB DLOAD"X",`.
- `$C659`: it follows the read helper `$C660` and tests the file header the chip returned; I did not trace which byte. Same method as for `$D122`: log the reads of `$BE80-$BEC0` after the transfer in one `USB PLOAD"X"` run and send me the first read whose value matters (PC and value).
- Not read yet: `$C457`, `$CA13`, `$CA2F`, `$CC41`, `$CC58`, `$D126` (you have `$F7`/`$FE`), `$D2CB`, `$D2DB`, `$D3DF`, `$D544`, `$D5B6`, `$D69E`, `$D781`, `$D884`, `$D96A-$D978`, `$DC53`, `$DD4D`.
Keep the table of results: put it in `results/` of your tree if it is yours to keep; I will cite it by name once it is there.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Every condition above is a reading of the code shape, not a test; the real chip.
