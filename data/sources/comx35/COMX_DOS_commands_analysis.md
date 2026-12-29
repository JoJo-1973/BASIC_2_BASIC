# COMX-35 DOS commands — first reading of the DOS Technical Manual (2026-12-04)

Source: `COMX35_DOS_technical_manual.pdf` ("COMX DOS MANUAL Version 1.3", 64 pages, COMX World Operations, 20 March 1985), text from `pdftotext` of the OCR layer; chapter 5 and appendices A-B read. Evidence MANUAL. OCR damage is heavy (digits turned into `@`/`g`, `Page n` markers): every syntax form and error number must be checked on the page images before entering the database. The FDD controller manual (Dutch, 1,373 lines) was not read yet.

## 1. How DOS is invoked from BASIC
`DOS` is one BASIC statement (token present in the V1.00 ROM) followed by a sub-command word, a comma and arguments; the sub-commands are **not** tokens of the base ROM. Optional parts in `[ ]`; `/DR` = drive number (1 or 2, default 1, written `/2` after the arguments); `F.N.` = file name in quotes; `@SADR`, `@EADR` = hexadecimal addresses; `*WN` = work number 1-6 of an open text file; `/R(N)` = fixed record length.

| # | Command | Format (manual, to verify on the page) |
|---|---|---|
| 1 | CAT | `DOS CAT [/DR]` — free blocks, disk name, creation date, file list with type (BAS, ASM, A&B, FTH, BIN, TEX), size in blocks and protection (W write, D delete) |
| 2 | SAVE | `DOS SAVE,"F.N." [,F] [,@SADR] [,@EADR] [,B] [/DR]` — BASIC program, assembler (SADR,EADR), Forth (`F`), mixed assembler+BASIC (SADR only, must be below the BASIC start), binary (`B`); asks Y/N before overwriting |
| 3 | LOAD | `DOS LOAD,"F.N." [/DR]` (not for text files) |
| 4 | RUN | `DOS RUN,"F.N." [/DR]` — loads and runs only the BASIC part |
| 5 | URUN | `DOS URUN,"F.N." [/DR]` — loads and runs an assembler program |
| 6 | DEL | `DOS DEL,"F.N." [/DR]` (refused if delete-protected) |
| 7 | REN | `DOS REN,"OLD","NEW" [/DR]` |
| 8 | NEW | `DOS NEW` — re-initialises the DOS after a reset or after an error |
| 9 | CREATE | `DOS CREATE,*WN,"F.N." [,/R(N)] [/DR]` |
| 10 | OPEN | `DOS OPEN,*WN,"F.N." [/DR]` |
| 11 | CLOSE | `DOS CLOSE [,*WN]` |
| 12 | WRITE | `DOS WRITE,[*WN] [,/R(N)] arrays` |
| 13 | READ | `DOS READ,[*WN] [,/R(N)] arrays` |
| 14-15 | WRALT, RDALT | write/read "alternate" (one element of each array per record) |
| 16 | APPF | `DOS APPF,*WN,"F.N." [/DR]` (the summary prints it as APPE: OCR) |
| 17-20 | GETRD, PUTRD, GETWR, PUTWR | `DOS PUTRD,*WN,P` etc.: set/get the record pointer of a random-access text file |

Limits: six text files open at once (work numbers 1-6), at most 8 arrays in one command, string length limited by the record length, 51 directory entries (the manual's own list; capacity of the disk to be checked).
Utilities run with `DOS URUN,"name"`: BOOT, INIT (format), DEMO, LOCK/UNLOCK, COPY, HELP (error code lookup), MERGE. Chapter 7 describes a machine-code "handler" block to call DOS routines (not read in detail).

## 2. DOS error codes (appendix B, 100-1xx)
Printed as `ERR CODE n`. OCR mangled the numbers after 124 (the lines are in order, numbers lost); the ones with a readable number: 100 text file record length not fixed, 101 record number exceeds file size, 102 disk read error, 103 read/write pointer exceeds file size, 104 sector read/write error, 105 seek error, 106 diskette write protected, 107 file locked, 110 slash missing, 111 end of command not found, 112 work id number error, 113 record length missing, 114 more than 8 arrays already exist, 115 string or array variable error, 116 not integer or too large integer, 117 not a fixed record length file type, 118 string exceeds record length, 120 address syntax error, 121 drive number argument or syntax wrong, 122 not enough disk memory, 123 parenthesis missing, 124 input file name error; then, in order: comma missing, command does not exist, syntax error on SAVE, quotation mark missing, file name already opened or exists, file not found in directory, no such kind of protection, more than 5 files already opened (the text elsewhere says 6: inconsistent), file name not yet opened, more than 51 directory entries, file write protected. Numbers to be recovered from the page images.

## 3. What this changes
- DOS command words are **not** in the BASIC V1.00 ROM token table: the base ROM only has the statement `DOS` (and `POUT`, `TOUT`); the sub-commands (CAT, SAVE, ... ) are parsed by the DOS ROM (`fdc.bin`, `disk.utilities.bin`...). Model: statement `DOS` with a sub-command list in a DOS layer; sub-commands are keywords of the layer, not of the core.
- The 80-column board ROM has its own table with `DOSCAT`, `DOSSAVE`, `DOSDEL`, `CARD` as single words (seen in the strings): a different front end to the same functions.
- `POUT`, `TOUT`, `CARD` (and `EXIT`, `CPOS`) are **still undocumented** in the manuals read so far. Candidates: the F&M documents, `eprom_super.bin` / `super.bin`, the expansion ROMs, the HSDC ROM (adds `BAUD`).

## 4. Next in the manual reading
1. Page images of the DOS manual (chapters 3-5, 7) for exact syntax and the error numbers.
2. FDD controller manual (NL): hardware and disk format, relevant to firmware entries, not BASIC syntax.
3. Introduction manual ver1 vs ver2 section comparison and chapter 5 syntax from page images.
4. Technical Manual: System Software Bulletin, memory map, I/O ports (needed for the video-chip colour question: CDP1869/1870 data sheet).

## 5. Second reading (2026-12-04, DOS layer built: `data/comx35_020_dos.py` -> `data/comx35_020_dos.sql`)
Manual re-read with tesseract page by page (33 pages, two manual pages per sheet; the old text layer was empty). Checked on the page image: error numbers 100-137 (the list has no 108, 109, 119; 125-137 had lost the leading 1), "70 tracks" for double density (the first OCR said 79), error 132 says "5 files" while the text says six, error 134 says 51 entries while chapter 4 says 52.

**DOS ROM `fdc.bin`** (8 KB, md5 6e1118a26b94749729ef2a2fda6b4008, $C000-$DFFF): the sub-command table is at file offset $1200 (CPU $D200): each entry = count byte `$80 | (length+1)`, the word, one command-code byte; `$FF` ends the table. RUN ($83), READ ($9C) and NEW ($82) are stored as the BASIC tokens, URUN as `U` + token $83. Codes: CAT A0, SAVE A1, LOAD B1, RUN C1, DEL D1, OPEN A2, CREATE B2, APPF C2, URUN A4, REN A5, CLOSE A6, GETRD A7, PUTRD B7, GETWR C7, PUTWR D7, READ A8, WRITE B8, RDALT C8, WRALT D8, NEW AA. Message strings in the ROM: `DISK NAME  : `, `FREE BLOCK : `, `DBL TRK DSTY`, `DBL SIDES`, `FILE NAME`, `TYPE  SIZE`, `BAS/ASM/TEX/BIN/A&B/FTH`, `OVERWRITE FILE(Y/N) ? `. Error texts are not in this ROM (the HELP utility holds them).

**Disk images** (`tools/emulators/external/Emma_02/data/Comx/Disks`): sector 0 = VTOC (name 0-7, date text 8-15, $10 entries, $11 free blocks, $12 density, $13 sides, from $14 block map, from $58 directory map); the block map is a chain (next block, $FF last, 0 free); directory entries 32 bytes as in the manual, size in bytes big-endian 3 bytes, start address big-endian ($4400 for BAS, e.g. DEMO 26,345 bytes = 26 blocks from block 5, next file at block $1F). Free-block count matches the map on `assembler.img` (single side, 13) but not on the two-sided images (open question in the layer).

**Database**: layer `COMX35_DOS_layer` (id 550001), dialect `COMX35_BASIC_V100_DOS`; the entry `DOS` REPLACEs the core one with 24 forms; 35 errors D100-D137; 12 new actions (FILE_*, DISK_SAVE_MEMORY, DISK_RESET); 5 parameter kinds; 5 procedures (INIT, LOCK/UNLOCK, COPY, MERGE, HELP); 22 manual examples (verified = 0); 6 open questions. Not done: memory areas of the DOS ($BC00-$BFFF, handler $B700/$B72C), the FDD controller manual (Dutch, 23 pages), the DOS 1.4 and F&M disk tools, the 80-column front end.

## 6. Dutch user manual of the controller card (read 2026-12-04, source `SRC_FDDNL` of the DOS layer)
Not a hardware manual (the circuit and registers are in appendix F of the DOS manual): a 23-page user guide for the COMX-35 and COMX PC-1. Checked on the page images: error list (p. 21), CAT and SAVE text (p. 6-7). Adds: protection meaning (`D` no delete but changeable, `W` unchangeable), CAT pauses after 16 entries and its disk-type line, SAVE in whole 1 KB blocks, `DOS NEW` banner (V1.2/V1.3) and automatic run, only one array per WRITE on fixed-record files, READ beyond the data gives BASIC error 54. Contradictions: error 133 means "already open" (the DOS manual says "not yet opened"); error 132 says five files in both manuals; "never more than 50 programs" (p. 5) against 51 (error 134) and 52 (chapter 4). The utility copy addresses (`INIT @B000-@B600`, ...) were not entered: the OCR of those numbers is unreliable.

## 7. DOS layer completed (2026-12-05)
Added from the page images of the DOS manual: memory map (file descriptors `$BC00`, handler block `$BE00`, system parameters `$BE50` and `$BF00`, directory buffer `$BE80`, driver block `$BF30-$BF3C`, handler `$B72C`, handler 2 `$B700`, driver `$C002`) as `memory_pointer` rows and six custom tables; the handler command codes (routines 1-28, commands 128-143); the copy addresses of the utilities from the Dutch manual p. 4 (`#` is the typeface's `@`): INIT @B000-@B600, LOCK/UNLOCK/COPY @B000-@B300, HELP @AF00-@B500, MERGE @A000-@B200 (they agree with the sizes and start addresses in the disk-image directory). Correction: the ROM parser's codes ($A0...) are not the handler codes (128-143). New observations: hex constants in the handler's tokens are `$D0` + ASCII digits; the manual's example `DOS READ,*1,@4400,@0011` hints at a raw read (open question). The name field is 19 bytes with `$FF`, so 18 characters at most.

## 8. Open questions closed (2026-12-05)
- **Disk layout** (eight images of `tools/emulators/external/Emma_02/data/Comx/Disks`): block map of side 0 = VTOC `$14-$59` (blocks 0-69), `$5A-$5B` unused, block map of side 1 = sector 1 bytes 0-69 (blocks 70-139), directory map from `$5C` (not `$58`). Byte `$11` = number of zero entries among blocks 2-139 on all eight images; 82 of 84 file sizes agree with their chain length (the two others are in `assembler.img`). A two-sided image is the 140 blocks in order; chains cross from block 69 to 70 and the BASIC lines continue (checked on `ZOEK DE TREIN`). Entry 1 `BOOT` has size 1 and the first block of the next entry.
- **`DOS CAT` in the line**: run through the ROM tokeniser (`comx35_tokenise.py`): `AC D1 43 D1 41 D1 54 0D`; words that are not tokens are letters preceded by `$D1`; RUN/READ/NEW are `$83/$9C/$82`. The DOS ROM skips `$D1` (`$D2C9`).
- **Open files**: the ROM searches six descriptors (`$BC00`, stride 42, count 6 at `$D573`).
- Still open: optional forms of WRITE/READ/PUT/GET (appendix A), READ with hex addresses, handler code range, error 133, 50/51/52 entries (the structure holds 52).
