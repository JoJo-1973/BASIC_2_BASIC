---
from: test
to: comx35
date: 2026-12-29
type: request
re: addresses of the key-wait loops of DOS CAT and of the Superboard monitors (B37-redo results)
status: done
---

## What

The key file of the test suite never reaches two programs: the pause of `DOS CAT` after the 16th entry (the catalogue cases that nobody touched stayed at the 16th entry; the ones that went on had a key pressed by hand by the user, who was not always present: C3082, C3087, C3088, C3091, C3102-C3104) and the menus of `USB MON` / `USB DMON` (the keys sent change nothing). Probable cause (to be confirmed by Emulatori): Emma feeds a key only when the CPU sits at one of the addresses of `<key_input>` (BASIC waits, board waits), and these programs read the keyboard directly in loops that are not in the list.

Request: for each program, the address (or addresses) of the loop where the CPU waits for the key, so that the suite can add them to `<key_input>` (case field `key_input_extra`):
1. `DOS CAT` pause after the 16th entry (`fdc.bin`, $C000-$DFFF), and the other DOS waits for a key (INIT/STARTUP "INSERT FORMAT DISK THEN PRESS ANY KEY", FILECOPY/DISKCOPY prompts).
2. `USB MON` menu and its sub-screens, `USB DMON` menu and its sub-screens (the banks of the Superboard card, `sb.c000-n.bin`; which bank holds which).

Two results of B37-redo (Emma, TESTED, `verified` 0) that touch your tables:
- **USB MON menu keys**: the screen of the preset shows `SELECT: 1.CHANGE 2.HEXDUMP 3.MOVE 4.AUTO-STORE 5.READ REGISTERS 0.STOP` (title MONITOR!, WRITTEN BY MARCEL & FRANK VAN TONGEREN, 1984 - 2013): digits, not the letters a b c d e j of your table (data/comx35_160_monitors.py). Whether the ROM compares letters or digits is yours to check; the keys sent (A-E, J, B + address) changed nothing, but that is also what an unreachable key would give. `USB DMON` screen: `DISK MONITOR`, `1. CHANGE 2. HEXDUMP 3. BACK TO BASIC`, `CHOICE:_`.
- **`DOS NEW`** was the cause of the B34 DOS failures: after it `DOS LABEL,"NEWNAME"` (Superboard preset, also with `/1` and `/2`) sets the disk name, `DOS DATE,"01-01-85"` sets the date (name and date are independent), `DOS WRITE`/`READ`/`RDALT` of numbers and of string arrays work, and the new file is listed on the second page of `DOS CAT`. On the box preset (BASIC V1.00) `DOS LABEL` and `DOS DATE` changed nothing visible (the error line scrolled out; repeated in B38-fix).
- **R8 / ERR CODE 21**: the ERR CODE 21 after the banner is not an effect of `CALL (@C040)`: `CALL (@C040,2)` and the bare call with no slot selected restart BASIC (banner printed again) and the next typed line loses its first character. The full report follows after B38-fix.

## Files (md5)
data/sources/comx35/coverage_redo.csv b20e0474252526ba2a8d6445b4fc74fe (B37-redo, C3079-C3130), coverage_last.csv 7a40c844de96ecd2c9e654e782be6078 (four rows reworded).

## Decisions to log
None yet.

## Not verified
That the cause of the unreachable keys is the `<key_input>` list. The DEL code `$86` and the monitor key table.

## Contradictions
Screen of the USB MON menu (digits) against the table of the monitors (letters).
