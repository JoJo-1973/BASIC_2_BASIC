---
owner: chat "Emulatori"
scope: COMX-35 internal emulator, device models: floppy controller, serial, character RAM and colour, cassette, D03, FDC select byte, Superboard
status: draft
last_review: 2026-12-26
cap: 15 KB
---

# Emulators: COMX-35 device models

All results are INFERRED unless a line says TESTED. Text API, configurations and debugger: [emulators-comx35-api.md](emulators-comx35-api.md). Framework: [emulators.md](emulators.md).

## Floppy controller (INFERRED from the card ROM and the Emma trace D05)

`devices/wd1770.py` models the WD1770 of the expansion box, read-mostly. Port 2 as in the Emma XML: OUT 2 with Q=1 selects the register (low 2 bits), OUT 2 with Q=0 writes it, INP 2 with Q=0 reads it, INP 2 with Q=1 reads INTRQ (bit 0); EF4 is DRQ (low = data ready); the FDC ROM also syncs on EF1.
Disk image: slot 0 key `disk0` in the machine JSON (`Disks/dos.1.4+f&m.disk.tools.img` in the Emma folder, not in the repository); 35 tracks, 2 sides, 16 sectors of 128 bytes, sectors numbered from 0; byte offset `((track * 2 + side) * 16 + sector) * 128`. Checked against D05: sector 15 of track 0 is the boot sector (`D4 32 2B` = CALL `$322B`, banner `COMX DOS V1.4`) and sectors 0..7 of track 1 give the first bytes read by Emma. Restore and Seek stay busy for 1149 and 2320 status reads (D05); Read Sector and Write Sector (copy in memory only) work; other commands finish at once. Drive and side latches (the other bits of the select byte) are not decoded: drive 0, side 0.
The controller answers only when slot 0 is selected with `OUT 1,02` (the DOS routines). `OUT 1,01` (the error routine) keeps the floating port 2 (status 03), which reproduces the D01 hang.
Result: `DOS` prints `COMX DOS V1.4`, `COPYRIGHT BY COMX - 1984`, `ERR CODE 126` and READY (C539, C104, C259), and the controller receives the same commands as in D05 (restore, read, seek 17, 8 reads). Checked unchanged: F1 acceptance (25049 of 58413), printer streams B00 4/4, B06 5/5, B09 15/15, D01 hang.

## HSDC serial (INFERRED, fitted on Emma files)

Output: the Q line is captured with `m.cpu.q_hook`; bit time 36.6 cycles. The Emma hex modem file (`serial.bin`) is the Q stream sampled per frame: from the falling start edge, bit k at `start + 36.6 * 0.96 * (k + 1.05)` cycles, LSB first. With this rule the `PSAVE` of `10 PRINT 1` and the `DSAVE` of `A=5` of the emulator equal `C1091.serial.bin` and `C1092.serial.bin` in 41 of 42 and 7 of 8 bytes; only the first byte differs (preamble, not explained). The fit gives 41 of 42 for many pairs of scale and phase: the values are one choice, not a measure.
Input: `m.serial_load(data, inv=1)` (config `hsdc_pal`) feeds `data` on EF4 as 8N1 frames, idle high, LSB first, 36.6 cycles per bit, starting when the PC first reaches `$0E15` (`start_binmodem_load` of the Emma XML); `inv=1` as `<ef pol="rev">4` of the XML. Fed with the Emma files as they are, the four cases of B19 agree with Emma: `PLOAD` of the PSAVE file gives `ERR CODE 57` (then `LIST` prints `0` and `ERR CODE 24`), `PLOAD` of the DSAVE file waits, `DLOAD` of either file gives `ERR CODE 58` and `PRINT A` prints `0` (C1093, C1094, C1096, C1097). Not matching: `RUN` after the failed `PLOAD` of C1093 hangs at `$2AE4` (Emma: `ERR CODE 21`). `BAUD` and the stop addresses of the XML are not modelled.

## Character RAM and COLOR (INFERRED from the ROM routine `$0CA7-$0CF3`)

`COLOR(n)` copies the glyph set into the character RAM while OUT 3 has bit 4 set (`F0`): glyph `code` goes to `$F400 + 16 * (code - $21)` (8 rows, each with bits 7-6 = colour index), running to `$FA2F`, over the page memory range. The machine routes writes of `$F400-$FFFF` to `m.cram` while that bit is set and keeps the page memory (`m.pmem`, text codes) unchanged. `comx_api.glyph_colours(m, code)` returns the 8 row colour indexes. `comx_api.cell_colour(m, i)` and `screen40_visible(m)` apply the project palettes (`data/comx35.py`: COLB from bits 7-6 of the last display OUT 3, index = bits 7-6 of the first glyph row, PCB = bit 7 of the page byte, background = OUT 3 bits 2-0): a cell whose colour equals the background is shown as a space. After `COLOR(1)`, `COLOR(0)`, `COLOR(12)`, `COLOR(13)` the typed lines appear (red) and READY and the prompts vanish, at the rows and columns of the Emma screen C471; the CTONE bit (OUT 3 bit 3) is not modelled. INFERRED; not compared pixel by pixel.

## Cassette input (INFERRED; checked against the Emma screens of B11 and B13)

`PLOAD` and `DLOAD` wait on EF4 at `$10DC` (V1.00); without a tape they wait for ever. `m.tape_load(edges, inv=0)` feeds EF4 from a list of `(cycle relative to the first edge, level)`; the replay starts at the first EF4 read. The list is the Q stream recorded with `m.cpu.q_hook` during `PSAVE`/`DSAVE`. Round trips on the bare PAL machine: `PSAVE`/`PLOAD` brings back `10 PRINT 1`; `DSAVE`/`DLOAD` gives `0 0` for the simple variables A, B and `5 7` for the array A(1), A(2), as Emma does (C243-C252). The WAV file format of Emma is not read.

## D03 (`CARD S4` with the box, INFERRED)

Emma (D03-a1, D03-a2) ends in the two-instruction loop `$C10C: LDN R8` (`M($41A3)` = 0) / `$C10D: BZ`. The emulator (`box_v104`, `CARD S4`) ends in the same loop with `M($41A3)` = 0. Only the end state is compared; the path before the loop is not replayed instruction by instruction. D02 (POKE) is obsolete.

## FDC select byte and drives (INFERRED, reading of `fdc.bin` by comx35, trace D05)

`OUT 2` with Q = 1 is the select byte: bits 1-0 the register, and a bit 2 / bit 3 one-hot drive select (D05 uses `$14`, `$17`, `$02`, `$04`; bit 2 set = drive 0, bit 3 = drive 1; a byte with neither keeps the drive). `OUT 2` with Q = 0 writes the register (`$14` is a command). The model keeps one image per drive (`disk0`, `disk1` in the slot entry); the second disk `f&m-heijmans.sw.img` is not mounted in any configuration. Side and density bits are not decoded. The images are only changed in memory.

## Superboard (`config='superboard'`, first approximation, INFERRED)

`machines/comx35_superboard.json` follows the memory map of the Emma preset as built by Test (B28-ex-sb): ROM `sb.0000.bin` at 0000, `sb.e000.bin` at E000, `sb.f800.bin` at F800, RAM 4000-BFFF, NVRAM F000-F3F7 (blank here), the banked slot 3 at C000-DFFF (`sb.c000-0..7.bin` plus 8 RAM banks; ROM bank N is selected by OUT 1 = $10 + $20 * N, bit 0 set = RAM bank: Emma `sb.config`), EF1 as a display square wave, key input at the interrupt routine (`$04D4`). It boots to the banner `tuvw BASIC V1.02 / SUPER BOARD V1.2 / F&M SCREEN EDITOR V2.00` and `READY`, as Test describes the Emma boot. Typed keys are echoed (Enter is key `$80`): the interrupt routine at `$E0E3` reads `INP 4` and `INP 2` every frame and, with the floating ports at `$FF`, overwrote the key with a fake one; `port_in_const` (`{"2": 0, "4": 0}`, INFERRED, applied when no card answers) fixes that. Enter now executes the line (`PRINT 1+2` prints `3` and `READY`). The editor reads the screen back with the CDP1869 character-memory access mode (data sheet p. 376): `OUT 5` with bit 0 of the command (address lines) set switches it on, `OUT 6` latches the page-memory cell from the address lines (low 10 bits, `cmem_readback.pagemask`), writes to `$F400-$F7FF` then store glyph rows of the code in that cell (the font loader `$0CA7`), and the reader `$EF55` reads `$F409`, which the model returns as the character code of the latched cell (TRIAL: comx35 read it as a glyph row, but the routine needs the code; INFERRED by the result). USB chip stub (`usb_stub`, INFERRED, first approximation): `OUT 2,$19` with Q=1 starts an exchange of one 64-byte block at `$BE80` (written by `$F8B6`, read back by `$F85A`); the stub answers with 2 header bytes `19 00` (guess) plus the written block echoed, and raises EF4 while answer bytes are left (port 5). The prompt `OVERWRITE FILE(Y/N) ?` is produced; the other USB messages need a real answer layout (status byte position unknown). NOT working yet: no real USB answers (port 6, status), no NVRAM file, no `printed_text` (the console output routine of the Superboard is not hooked), the video differs (page memory read as the F&M editor writes it). No Emma result exists yet to compare with (B28-ex-sb not run).

## F&M BASIC V2.00 (group 5, INFERRED)

`F&M Basic.comx` (9106 bytes) is a BASIC memory image: bytes 0-4 `06 COMX`, bytes 5-14 five big-endian offsets from `$4400` (DEFUS table `$230C`, end of program `$2383`, strings, arrays and end of data `$238C`), then 9091 bytes of data placed at `$4400` (so `$5000` is file offset 3087, code `REQ SKP SEQ`). The loader (scratch `fm1.py`, not in the repository) copies the data to `$4400` and sets the five BASIC pointers (`$4281`, `$4283`, `$4292`, `$4294`, `$4299`) to `$4400 +` offset; `CALL (@5000)` on config `box` then shows `F&M BASIC V2.00` and `READY` (checked on the screen). Typed lines are read from the screen text (`screen40_visible`), where a typed line ends with a `.` cell.

