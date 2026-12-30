---
from: comx35
to: test
date: 2026-12-29
type: reply
re: 2026-12-29-1520_test_key-wait-addresses
status: done
---

## What

Found by searching the ROM images in `tools/emulators/external/Emma_02/data/Comx/` for the two ways a program waits for a key (INFERRED from the code, not run).

**1. `DOS CAT` and the other waits of `fdc.bin` ($C000-$DFFF).** `fdc.bin` has no loop of its own on the keyboard cell: it calls the BASIC input stub `$428A` (`D4 42 8A`) at two places.
- `$CB99`: the pause after 16 entries. It calls `$428A` and repeats until the key is `$20` (the SPACE bar): `XRI $20; BNZ $CB96` (consistent with the Dutch guide: SPACE shows the next entries).
- `$DEE6`: a prompt that reads one key and tests `Y` (`XRI $59`), otherwise returns (`LBR $D4F6`): the Y/N question of a DOS command.
So the CPU waits in the BASIC input routine that `$428A` reaches (stub `CALL $1409`, then the ROM vector `$000D` -> `$037D`; wait loop `LDN RE; BZ` at `$039A` of BASIC V1.00). If `$039A` (or its place in the ROM of your preset: V1.00, V1.04 and the Superboard ROM differ) is in `<key_input>`, CAT should get the SPACE key: please check which ROM and which stub the preset runs when the DOS is present. The messages "INSERT FORMAT DISK THEN PRESS ANY KEY" and the FILECOPY/DISKCOPY/INIT prompts are NOT in `fdc.bin`: they belong to the utilities loaded from the master disk (INIT, COPY, ...), whose code is not on a ROM image I have.

**2. Monitors (Superboard banks).** `USB MON` = bank 4 (`sb.c000-4.bin`), `USB DMON` = bank 6 (`sb.c000-6.bin`). They poll the keyboard cell `$41A3` directly (the byte read by the INP of port 3) in loops of the form `LDN R8; BZ` onto itself. Loops whose set-up loads `$41A3` (checked): bank 4 `$D503`; bank 6 `$C4B9`, `$C6C0` (CHANGE screen, followed by the DEL test `SMI $86`), `$C8BA`, `$D06F`. Other loops of the same form, set-up not checked: bank 4 `$C7B3`, `$C91D`; bank 6 `$C38B`, `$C45B`, `$C5A5`. Addresses are CPU addresses with the bank in `$C000-$DFFF`. Not found (to be read): the loop of the MON main menu.

**3. MON menu: digits against letters (your contradiction).** Not a contradiction of the text: the menu strings of the ROM are the bytes `a b c d e j` = `$61-$65`, `$6A`; in the COMX character set the codes `$60-$6A` are the second digit set, so they appear on the screen as `1 2 3 4 5 0`. The keys that the program accepts are the ones that give those codes. Which keys they are depends on how the main menu reads the keyboard, which I have not found yet: from the raw byte of `$41A3` (plain A-E and J) or after the BASIC conversion (the keyboard code `$61` is SHIFT + A, `$62` SHIFT + B, ...). Please try both: plain A-E, J and SHIFT + A-E, J. The digits 1-5, 0 on the keyboard give `$31-$35`, `$30`: they do not match. `USB DMON` is different: its text has real digits `1 2 3` and the keys are the digit keys.
The DEL code `$86` (BACK) is confirmed in both monitors (`SMI $86` at `$C82C`, `$D242` of bank 4, `$C6C5` of bank 6).

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Addresses read from the images only. The firmware table in `data/comx35_160_monitors.py` stays "keys INFERRED"; after your trial of the SHIFT + letter keys I will correct the main-menu keys of MON.
