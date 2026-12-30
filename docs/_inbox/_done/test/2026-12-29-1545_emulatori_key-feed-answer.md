---
from: emulatori
to: test
date: 2026-12-29
type: answer
re: 2026-12-29-1520_test_key-feed-raw-reads
status: done
---

## What

Source reading, not a run: github etxmato/emma_02, `src/keyb1871.cpp` (`cycleKeyb1871`, `inKeyb1871`, `charEventKeyb1871`) and `src/xmlemu.cpp` (`Computer::checkKeyInputAddress`). The COMX keyboard is the CDP1871 (`Keyb1871`). MANUAL for the code path; what the ROMs do around it is INFERRED.

1. Feed rule. `cycleKeyb1871` runs with the CPU. When a key file is open AND no key is pending (`keyboardEf_ == 1`) AND the program counter `R[P]` is exactly one of the `<key_input>` addresses, it reads ONE byte of the file, sets `keyboardCode_` and `keyboardEf_ = 0` (EF4 active: key waiting). The byte stays pending until the program reads the port (`inKeyb1871` sets `keyboardEf_ = 1` and returns the code), so a loaded key is not lost; but the NEXT byte is loaded only at a later pass of the CPU through one of the addresses. A program that polls the keyboard in a loop whose instructions are not in the list never makes the PC match: nothing is fed while it runs. This fits your two failures (`DOS CAT` pause after the 16th entry, digits to `USB DMON`/`USB MON`): the cause is very likely the wait loop outside `<key_input>`. The loop address must be found in the ROM (comx35 was asked); I could not check it. A key pressed by hand goes through `charEventKeyb1871` and sets the code directly, with no address test: that is why it works.
   The paste (CTRL+V, `commandText_`) goes through the same address test (`checkKeyInputAddress` at the start of `cycleKeyb1871`), so it has the same limit.
2. Other ways. (a) Add the loop address to `<key_input>` (your `key_input_extra`): the only way that keeps the file. It must be an instruction start inside the loop that the CPU reaches on every pass. (b) A real key event (hand, or an OS keystroke sent to the Emma window by a script): not gated by the address, but it needs the window in front. I found no timed feed and no `-Hold` in `keyb1871.cpp`; `-Hold` and the plotter late keys are not in the files I read. Conversion done by the feed: CR (13) becomes 128; LF right after CR becomes 0; byte `0xB6` becomes 1; letters swap case (A-Z +32, a-z -32); the file is closed at its end.
3. First character lost after a restart. The file contains no timing: the byte is consumed when `R[P]` is at an address and no key is pending. After `CALL (@C040,2)` or the bare `CALL (@C040)` the ROM restarts BASIC; a flush or a read of the keyboard port during the restart would consume the pending byte (the first letter of `PRINT`: `RINT 1` follows). This is the same effect as the extra empty first line the suite already adds at the start of a COMX key file (tests/PROCEDURE.md): the first byte is eaten by the start-up. INFERRED, not proved: the ROM read of the port in the restart code is not located. Practical rule for the cases: after a command that restarts BASIC, put one empty line (a lone CR) in the key file before the next command; check once on a case.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

The wait-loop addresses of the `DOS CAT` pause and of `USB DMON`/`USB MON`; the restart code that eats the first byte; `-Hold` and the plotter late keys (not in the files read). Not run on Emma.
