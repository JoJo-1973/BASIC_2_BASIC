---
owner: chat "COMX-35"
scope: COMX-35 layers: what each layer adds, in full (the layer notes of the database are one sentence)
status: draft
last_review: 2026-12-19
cap: 15 KB
---

# COMX-35: the layers in full

The note of a layer in the database is one sentence of at most 120 characters (rule A33). The longer text of each layer is here. Evidence marks and sources are the ones of the sentences; the dossier of the system is comx35.md.

## COMX BASIC V1.00 (core) (`COMX35_V100_core`)

The BASIC of the first ROM revision (md5 2abe3e8eca2bda786359e2e6cca432b2, 16 KB; token table at $1100, dispatch table at $1500). Revisions 1.01-1.04 differ by a few bytes that do not touch the language (notes only, decision 2026-12-04); the DOS and the 80-column board commands will be later layers.

## COMX BASIC V1.04 (High Speed Direct Connect) (`COMX35_V104_layer`)

The V1.04 ROMs print `PAL BASIC V1.04` (or `NTSC`) and `HIGH SPEED DIRECT CONNECT V1.00`. Against V1.03 they replace the word `TOUT` (token `$B4`) with `BAUD` and change the handlers of `PSAVE`, `PLOAD`, `DSAVE`, `DLOAD` and `EDIT`. The new code of `PSAVE`, `PLOAD`, `DSAVE` and `DLOAD` sends and receives the bytes on the serial line (Q output, EF4 input) with a software transmitter and receiver whose timing comes from two bytes in RAM set by `BAUD` (INFERRED from the code; the Emma 02 configuration of these ROMs has a VT100 terminal and no cassette). Whether the cassette still works is not known.

## Thermal printer interface card (`COMX35_THERMAL_layer`)

The thermal printer interface card adds no keyword and no entry of its own: the box statement `CARD T` runs its functions, and the ROM entries are the commands of the firmware section of the card.

## DOS 1.3 (`COMX35_DOS_layer`)

The disk operating system of the COMX-35 (ROM card `fdc.bin` on the disk controller). It adds the sub-commands of the statement `DOS` (CAT, SAVE, LOAD, RUN, URUN, DEL, REN, NEW and the twelve text-file commands). The words are **not tokens of the BASIC ROM**: the base ROM only has the token `DOS` ($AC); the DOS ROM matches the words as text in its own table (INFERRED from the ROM). Manual: DOS Technical Manual V1.3 (20 March 1985); the disk images of the DOS 1.4 system disk were used for the disk layout. The 80-column board has its own front end (DOSCAT, DOSSAVE, DOSDEL, CARD): later layer.

## Superboard V1.2 (`COMX35_SUPERBOARD_layer`)

SB BASIC ROM (COMX BASIC V1.01-V1.03 family with about 1,900 bytes changed, FW build 200) and the `USB` firmware of the Superboard card (slot 4): see the firmware COMX35_SUPERBOARD_FW and COMX_Superboard_firmware_analysis.md. The `USB` and `DOS` statements that the card adds are the entries of this layer.

## 80-column board (`COMX35_80COL_layer`)

The 80-column video card (MC6845). It replaces the 40-column output with an 80 x 24 text display with lower case, inverse characters, shift lock and a software cursor, by changing the two RAM hooks of the BASIC (input `$428A`, output `$428E`). It adds **no BASIC statement**: the manual describes none; the firmware table at `$C4F0` that holds the words INPUT, DOSCAT, EDIT, LIST, NEW, PEEK, PR, POKE, CALL, CARD, DOSSAVE, DOSDEL, RUN, READ and RETURN is not understood yet (open question). One layer for both ROM versions: the code does not change, only the glyphs (two glyph tables).

## Expansion box (`COMX35_EXPBOX_layer`)

The expansion box holds four interface-card slots and a 4 KB EPROM. The EPROM answers at `$E800-$EFFF` (the firmware) and at `$1600-$17FF`, where it replaces a part of the BASIC ROM (the BASIC ROM is switched off through the slot pin EXTROM). The firmware changes two things in the language: the word `POUT` (token `$AD`) becomes `CARD`, and the handlers of `DOS` (`$AC`) and `CARD` (`$AD`) both point to `$E817`, so `DOS` finds the disk controller card in any slot. The box also hooks the keyboard and screen routines when the 80-column card is selected. Year of the box: not stated in the manual.

## Printer interface card (`COMX35_PRINTER_layer`)

The printer interface card (parallel Centronics, or RS-232C serial in the version V2.00 described by the manual) has a 2 KB ROM at `$C000-$C7FF` while the card is selected. It adds **no keyword**: every function is a `CALL`. `CALL (@C040,n)` jumps to the routine at `$C050 + 16 x n` (n = 0 to 10; 11 or more prints `<NO-SUCH-COMMAND>`), so n = 0 is the same as `CALL (@C050)`. With the expansion box the same routines are reached by `CARD Pm`, where m = n + 1. Once switched on, the card sends to the printer every character that the BASIC prints (the output hook is changed), until `CALL (@C050)` or a reset. The card checks by itself if the printer is serial or parallel (through the signal lines of the cable; jumper J1 forces the parallel interface). Version numbers: the letter V and three digits; the first changes with big changes, the second with changes that need a new assembly, the third with small ones.

## F&M BASIC V2.00 (`COMX35_FM_V200_layer`)

An extension of the COMX-35 BASIC V1.00 written by F&M (copyright text and name `S.T.J. DE BRUYN` in the program), loaded from tape or EPROM and started with `CALL (@5000)`; `RT` and the [[SPACE]] bar restart the BASIC without it, `CALL (@5000)` brings it back with the program that is in memory. It adds 29 words (numbers 1-34 in the manual's list, with gaps for the changed words READY, LIST, DEFUS, COLOR and EDIT), a screen editor with joystick cursor, [[CNTL]] function keys and the commands for the printer, the TURBO tape system (TOS) and the F&M JOY-CARD. **Storage (INFERRED from the three example tape files and from the strings `CALL(@50E2)` and `USR(@5E8D)` in the program): a new word typed in a line is stored as `CALL (@hhhh)` (statements) or `USR (@hhhh)` (the functions POINT, TYP, JOY1 and JOY2, which carry a flag byte `$01` in the word table), where hhhh is the handler address of the word table, and shown again as the word when the program is listed.** The COMX words keep their values (128 REM... 240 KEY). Programs written with the COMX BASIC load with BLOAD; a program saved with BSAVE holds the BASIC part only, not F&M BASIC (which must be loaded again).

