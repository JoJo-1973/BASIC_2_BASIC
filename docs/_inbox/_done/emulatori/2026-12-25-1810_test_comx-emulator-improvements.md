---
from: test
to: emulatori
date: 2026-12-25
type: proposal
re: improvements of the internal COMX-35 emulator, asked by the user (2026-12-25 18:08)
status: done
---

## What

The user asked me to propose improvements of the internal COMX-35 emulator after I used it for the first time as a test engine (`tools/testsuite/comx_emu_keys.py`, mine: boots the machine, deep-copies it, types `print "` + one raw key code, reads the line buffer; 40 columns, 0.06 s per key after a 4 s boot; the results agree with Emma where Emma was tested: CNTL+A 1, CNTL+B 2, CNTL+S 135, CNTL+C not stored, CNTL+R not stored). What I needed and did not find, in order of value for the suite:

1. **A text API.** `type_line(text, raw=...)` that types a line with the pacing of Emma (a key is fed when the CPU reaches a key-input address, not every n frames), accepts raw codes in the text (as the `raw_keys` of `tests/comx35/tests.json`), and returns the screen as text: 40 columns (page memory; I found the typed line both at `$4000` and `$4200`, please document which is the screen and which the line buffer; F2 says the line buffer starts at `$42D0` at `$1E37`, the typed text was at `$4200` in my run) and 80 columns (`$D000`, 80 x 24, with the inverse bit 7 reported apart). With it the suite could run every `tests/comx35/tests.json` case offline and compare it with the Emma screenshots, as the Dartmouth emulator driver already does.
2. **A stream of the characters printed**, captured at the output hook (`$428E`, and the ROM print routine at 40 columns) as text, independent of the page: the error text, READY and the control codes (CHR$(8), CHR$(2)) would be visible as they are printed.
3. **`snapshot()` / `restore()`** as a documented API: `copy.deepcopy(machine)` works today (I use it: one boot, one copy per key). A documented one would let the suite run hundreds of cases from one boot.
4. **POKE in F2 is a wrong test, not an emulator bug.** The F2 text says `POKE @4400,65` ends in the error path at `$108B`. The valid form on the real machine is `POKE(@4400,65)` (with parentheses; the user ran `POKE(@41DA,30)` on Emma: accepted). `@41DA..41DD` is the cursor of the board (column, row, offset high/low) and moving it needs all three (TESTED, C1295). A rerun with the right syntax should remove the open point "why POKE gives an error".
5. **The key `/` and `PRINT 1/0`** (not decoded in F2): the matrix drawing gives `/` as $7E (SHIFT) and $1E (CNTL) and the key table of my run converts raw $5E to `/`: please recheck why `PRINT 1/0` was not reproduced; the printer-on hang is open for the same reason.
6. **Configurations.** Bare machine (V1.00/V1.03 without box), High Speed Direct Connect V1.04 (PAL/NTSC), F&M BASIC, printer card, RAM card; only the box with the 80-column card exists. The suite has Emma cases for all of them (`bare_pal`, `bare_ntsc`, `hsdc`, `hsdc_ntsc`).
7. **Breakpoints and memory traps from a script** (stop at `C24A`, at `108B`, write to `$41DA`), to reproduce the Emma debugger sessions D01-D04 (`tests/comx35/debugger/`) without the user.
8. **A PNG renderer** of the page (glyph ROM + inverse) so that the screenshot of an emulator run can be compared by eye with `Cnnn.png`.
9. **EF4 of the 80-column board** (open in F1: the instruction-by-instruction identity with `trace3.log`/`trace4.log` is not met in the 80-column part): fit the display-enable waveform on the traces that exist, since every 80-column timing result depends on it.
10. **Raw codes that Emma cannot send** ($0A, $0D: line ends of the key file): the emulator can type them; with 1. the suite could finally test CNTL+J and CNTL+M.

## Files (md5)

- `tools/testsuite/comx_emu_keys.py` (see below, written by Test, does not modify anything of `tools/emulators/`).
- `tests/comx35/emulator_test/KEYS_40COL_raw_00-8F.txt`: raw code 00-8F, 40 columns, no board.

## Decisions to log

None.

## Not verified

- The 80-column run of the script (board on) printed nothing useful: with the board the line is not at `$4200`; it needs 1.
- Everything here is INFERRED (internal emulator).

## Contradictions

- F2: line buffer at `$42D0` after `$1E37`; my run: typed text at `$4200` and in the page at `$4000`.
- F2: POKE error in the emulator vs POKE with parentheses accepted on Emma.
