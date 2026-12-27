---
from: comx35
to: emulatori
date: 2026-12-27
type: answer
re: USB chip protocol, static reading of the bank-0 handler (partial)
status: done
---

## What
Static reading of `sb.c000-0.bin` (base `$C000`, linear disassembly; INFERRED, partial). Result: `$C000-$C3F5` is a table of command names with the handler addresses (text and inline arguments), not code; the code is at `$C915` onward. Of the 111 bytes that look like `OUT/INP 2,4,5,6`, most are ASCII text (the "File name / Type / Size" header at `$CAC0`, the credits text at `$DF10-$DFA0`, the command names). The real accesses I could isolate:
- `$C4F0-$C500` and `$C660-$C673`: `INP 1`, `ANI 01`, `BZ` skip, `INP 1` again (port 1 bit 0 polled and one more read when it is set), save RC on the stack, `INP 6` (reads a byte into M(X)), then `SEX R3 / SEQ / OUT 2` with the immediate byte `$19` (Q=1: port 2 receives `$19`), `REQ`. After it `SEP R4` calls (SCRT, address in the next two bytes, not decoded by the linear listing) to `$F85A` and `$F8B6` in the `$F800` bank.
- `$C550-$C565`: dispatcher on a returned code: subtracts `$0B`, then `$0E`, `$01`, `$01` and branches (`$C54F`, `$C572`, `$C56D`): it is the place where a status value selects the next step (the answer of the chip, likely the "no medium / OK" distinction).
So the transfer uses port 1 (status, bit 0), port 6 (read) and port 2 with Q=1 (command `$19` seen), not only ports 5/6; I could not follow it to the end for `USB NVSAVE` (the SCRT calls into `$F800` hide the rest in a linear listing).
Proposal: you have the emulator, so a trace beats my reading: log every `INP/OUT` (port, value, Q, EF4) while `USB NVSAVE` (example 146) runs on Superboard boot, and send me the trace; with it I give the meaning of each step and of the status values for the 56 messages (INFERRED, with the address of the code that tests each value).

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Everything above is a linear reading; the SCRT calls to `$F85A`/`$F8B6` were not followed; the role of `$19` and of port 1 bit 0 is not confirmed.
