# COMX-35 Superboard V1.2: analysis of the firmware images (2026-12-05)
Images: `tools/emulators/external/Emma_02/data/Comx/Usb FW/` (`sb.0000.bin` 16 KB, `sb.c000-0..7.bin` 8 KB each, `sb.e000.bin` 4 KB, `sb.f800.bin` 2 KB, `sb.config`), manual `Superboard_V1_2_Manual.pdf`. Disassembled by hand, nothing run.

## Which BASIC it comes from
`sb.0000.bin` against the COMX ROMs, byte by byte over 16 KB: `comx35.1.1.bin` 1,928 differences (106 regions), `comx35.1.2.bin` and `comx35.1.3.bin` 1,930, `comx35.bin` (V1.00) 1,929, the 1.04 ROMs 2,747. The V1.01-V1.03 ROMs differ among themselves by 2-5 bytes (see COMX_charsets.md), so the SB ROM derives from the **V1.01-V1.03 family, closest to `comx35.1.1.bin` (V1.01 if the files are numbered like the versions)**; the exact one cannot be told apart by 2 bytes. The ROM is not "a few patched bytes": about 1,900 bytes change, the start-up code (`$0019-$0257`, the copyright banner is gone) is rewritten, and the changes in the language are those listed in COMX_Superboard_notes.md.

## The card ROM banks (C000-DFFF, slot code = bank x 32 + `$10`)
| bank | content | title at `$C003` | note |
|---|---|---|---|
| 0 | `$C010` `LBR $C915` (USB handler), USB command table `$C013-$C3F5` (112 records), PSAVE/PLOAD/DSAVE/CD routines | `SBV1.2 - MAIN` | `data/sources/comx35/COMX_SB_usb_command_table.csv` |
| 1 | text errors (`$C10B` finds and prints an error text) | `SBV1.2 - ERR` | slot code `$30` |
| 2 | HELP text per command (`$C216-$D95D`) | `SBV1.2 - HELP` | `$50` |
| 3 | DOS (disk) | `SBV1.2 - DISK` | `$70` |
| 4 | monitor | `SBV1.2 - MON` | `$90` |
| 5 | tennis game | `SBV1.2 - TENN` | `$B0` |
| 6 | disk monitor | `SBV1.2 - DMON` | `$D0` (the LET CARD checks live here) |
| 7 | space game | `SBV1.2 - SPAC` | `$F0` |
RAM banks 8-12 are free for the user, 13-14 are used by DISKCOPY and FILECOPY, 15 (`$C000-$DFFF`) is the firmware's swap area and buffers (manual appendix B). Bytes `$C000-$C002` of every ROM bank: `00`, id (`$21` bank 0, `$22` the others), slot code.
The USB table's slot code says in which bank the routine of a command lives: `$D0` bank 6, `$F0` bank 7, `$30` bank 1, `$50` bank 2, `$70` bank 3, `$90` bank 4, none = the table's own bank (0).

## `CARD` in the SB expansion ROM (`sb.e000.bin`, `$E800-$EFFF`)
Dispatch `$E817`: `B` `$EA69`, `F` `$EBD5`, `P` `$E9AA`, `Q` `$EB0A`, `S` `$EB57`, `T` `$E8FB`, any other letter `$EC9D` (error 90). Bx: x 0-14, the bank bits go to the slot latch (output 1) and to `$BF42`; no call to the card. Sx: x 0-4, keeps the bank bits, selects the slot, reads the id at `$C001`; id 4 goes to `$EC33` (80-column), id below 4 only selects, id 5 or more calls `$C010` of the selected bank. In the original box ROM the same dispatch has `B` `$EA6D`; the SB rewrites B, F and S.

## Other images in the folder
- `usb_super.bin` (8 KB): the old firmware `USB CARD V1.0` (id 33, slot code `$0B`), three `LBR` at `$C010` (`$C742`, `$C453`, `$CD00`): registered as `COMX35_USB_CARD_V10`.
- `super.bin` and `eprom_super.bin` (2 KB each) are **not** Superboard images: both contain `F&M EPROM SWITCHBOARD,` (`CURRENT EPROM =`, `EPROM NOT AVAILABLE`, `PROGRAM LOADED`, `START WITH RUN`). `super.bin` differs by 32-33 bytes from `f&m.eprom.board.1.2.bin`/`1.1` (same start `9F 73 8F 73`); `eprom_super.bin` starts with a card header (`C0 E3 30`) and differs by about 343 bytes. They are variants of the F&M EPROM switchboard (see the F&M EPROM Switchboard folder), their purpose in the Superboard setup is not known.

## NVSAVE: the status byte `$BE93` and the second exchange (2026-12-27, static reading of `sb.c000-0.bin`, INFERRED)
- `$D11E-$D132` (bank 0, after the command exchange): `LDI $93; PLO R8; LDN R8` loads the byte at offset +19 of the answer block (`$BE93`), then `D = byte + 9 - 7`: byte `$F7` runs a call to `$C410` and falls through; byte `$FE` jumps to `$CC41` (another path: call `$C410`, loop on the exchange `$C8xx` until `$BE80` = `$FF`); byte `$FF` jumps to `$D160` (D = 0, return: no prompt, the command goes on); any other value, `$00` included, calls the inline text routine at `$D368` with "Overwrite File(Y/N) ? " (the text follows the call). Emulatori's sweep agrees: only `$FF` at +19 removes the prompt. Reading: +19 is a status code of the chip, `$FF` = nothing to overwrite; "file exists" is the reading of the other values (the meaning of `$F7` and `$FE` is not known).
- After the prompt (`$D14D`): a key is read by a call to `$428A` (BASIC ROM); `Y` (`XRI $59`) sets bit 7 of the command byte `$BE80` (`01` becomes `81`, "overwrite confirmed") and calls `$C514`; any other key returns at `$D162` with D nonzero.
- `$C514` = `call $DDDE; if D = 0 call $DDF1; return`: `$DDDE` writes the 64-byte block at `$BE80` (RE = `$0040`, helper `$C4ED`), `$DDF1` reads the 64-byte answer back into `$BE80` (RE = `$0040`, helper `$C65D`), the same pair as the first exchange. After the second answer the function sets D = 0 and returns: the block is not tested again here. So the second exchange needs the same shape as the first (2 header bytes and 64 bytes); the content is free for this function.
