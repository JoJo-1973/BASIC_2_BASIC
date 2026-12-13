# DOS disk format (moved out of the entry notes, 2026-12-13)

**Disk format (DOS 1.3/1.4; manual chapters 3-4 and appendices C-F, checked on three disk images).**

| Item | Value |
|---|---|
| Sector | 128 bytes, 16 sectors per track (numbered 0-15) |
| Tracks | 35 (48 tpi) or 70 (96 tpi) per side; one or two sides |
| Capacity | about 138 KB per side-pair of tracks; 140 blocks of 1,024 bytes on a 35-track two-sided disk |
| Block | 8 sectors (two blocks per track) |
| Track 0 | sector 0 volume table (VTOC), sector 1 block-map extension, sectors 2-14 directory (4 entries each), sector 15 handler |
| VTOC | bytes 0-7 disk name; 8-15 date (text); $10 entries used; $11 free blocks; $12 density (0 single); $13 sides (1 = two); $14-$59 block map of side 0 (blocks 0-69: entry n = next block of the chain, $FF = last block, 0 = free; blocks 0 and 1 are track 0), $5A-$5B unused; sector 1 bytes 0-69 block map of side 1 (blocks 70-139, only on two-sided disks); $5C-$68 directory map (one byte per directory sector 2-14, bit mask of the used entries: $0F = four entries). The free-block count `$11` equals the number of zero entries among blocks 2-139 on all eight images checked |
| Blocks and sides | A two-sided image is the 140 blocks in order: bytes 0-71,679 are side 0 (blocks 0-69), the rest side 1 (blocks 70-139); a chain goes from block 69 to block 70 and the data continues without a break (tokenised BASIC line numbers checked on `f&m-heijmans.sw.img`) |
| Boot entry | Entry 1 is `BOOT` with size 1 and the same first block as the next entry: it points at the boot program |
| Size field | Exact number of bytes in the chain (the last block is partly used): 82 of the 84 directory entries of the eight images agree with the length of their chain (the other two are in `assembler.img`) |
| Directory entry (32 bytes) | 0 entry number; 1-19 name ending in $FF; $14 attribute (bit 0 write protected, bit 1 delete protected); $15 type ($01 BAS, $02 ASM, $04 TEX, $08 BIN, $10 A&B, $20 FTH); $16 record length (0 for a sequential file); $17 first block; $18-$1A size in bytes (big-endian); $1B-$1C starting address (big-endian; default $4400) |
