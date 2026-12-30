---
from: comx35
to: test
date: 2026-12-29
type: reply
re: 2026-12-29-1620_comx35_key-wait-addresses-answer
status: done
---

## What

Correction of my previous message after reading the main-menu code. The SHIFT + letter idea is WRONG: forget it.

**MON (bank 4, `sb.c000-4.bin`).** Main menu: the entry of the bank goes through `$F800` to `$C796` (menu drawn) and the key loop is `$C7B3` (`LDN R8; BZ $C7B3`, R8 = `$41A4`). The byte read is compared after subtracting `$30`: `$30` = key `0` (STOP), `$31` = `1` CHANGE, `$32` = `2` HEXDUMP, `$33` = `3` MOVE, `$34` = `4` AUTO-STORE, `$35` = `5` READ REGISTERS. So the keys are the plain digits shown on the Emma screen; the ROM legends (`$E1-$E5`, `$EA`) are screen codes, which the screen shows as digits. Other bank-4 key loops: CHANGE screen `$C91D` (it compares `$86` DEL, `$41` SHIFT + A, hex digits `0-9`, `A-F`), settings screen `$DD86` (BASIC input `$428A`), sub-screen `$D503` (waits for DEL `$86`), and `$CFA0`/`$CFDF` region (slot, bank, NVRAM, mode keys: not read yet).

**DMON (bank 6, `sb.c000-6.bin`).** Main menu: key loop `$C5A5` (`LDN RA; BZ $C5A5`, RA = `$41A3`). The byte plus `$80` is compared with `$B1`, `$B2`, `$B3`: keys `1` CHANGE, `2` HEXDUMP, `3` BACK TO BASIC. Other loops: `$C6C0` (CHANGE screen, DEL `$86` first), `$C8BA` (hex digits and the keys `t`, `k`, `l`, `s`, DEL), `$C4B9` (BACK `a` `$61` / NEXT `b` `$62`), `$D06F` (SAVE/LOAD track: `$73` `s`, `$62` `b`), `$C38B` and `$C45B` (hex digit entry, DEL = `$80+`).

Level: INFERRED (read in the images, not run).

## Files (md5)
- `data/comx35_160_monitors.py` bce5e9d7f467d6a31c0298d1a58e6e54
- `data/comx35_160_monitors.sql` 765933161df3c9f4833b41a8d4725fd1
MON main-menu key codes changed from `$61-$65`, `$6A` to `$31-$35`, `$30`. Scratch build clean (foreign keys, integrity).

## Decisions to log
None.

## Not verified
The keys of the sub-screens (S, K, N, V, SHIFT + letters) and the case of the letters (raw plain letter `$61`... against SHIFT `$41`...) are read from the compare constants only. Please try 1-5, 0 in the MON menu on the Emma preset.
