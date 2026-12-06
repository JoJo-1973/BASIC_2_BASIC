# COMX-35 80-column board: analysis (2026-12-05)
Sources: `80colomcard.pdf` (11 pages, read on the images), `80column.1.0.bin` / `80column.1.1.bin` (disassembled with `/tmp` script based on `tools/1802/dis1802.py`; the COMX call convention is `D4 hi lo` = CALL, `D5` = RETURN). Nothing was run on a real board or in an emulator.
- Image layout: code and tables `$C000-$C5FF`, font `$C800-$CFFF` (offset `$800`). v1.0 and v1.1: same code, 33 bytes differ (version digit and glyphs).
- Hooks: the BASIC stubs `$428A` (input) and `$428E` (output) are `CALL addr; RETURN`; the firmware (init at `$C011`) writes `$C0E9` at `$428B` and `$C24A` at `$428F`. The manual says `$C0EA` and `$C1BC` (`$C1BC` is the self test).
- Variables: `$41D8/9` home address, `$41DA` column, `$41DB` row, `$41DC/D` cursor offset, `$41DE` inverse mask (`$80`), `$41DF` keyword mode, `$41E0` case mask (`$20` at start). The manual's `$B000-$B005` are not used by the code.
- Output dispatch `$C29B`: `$0D`, `$0A`, `$86`, `$82`, `$80`, `$81`, `$83`, `$08`, `$0C`, `$11`, `$02`, `$14`, `$06`; everything else is written after XOR with `$41DE`. `$84` and `$85` are not handled.
- Input `$C0E9`: polls `$41A3`; `$0C/$08/$02/$06` executed at once; `$80` becomes `$0D`; letters XOR `$41E0`; others through the ROM conversion `$0571` (table `$057D`).
- Keyword mode (CNTL-F): the table at `$C4F0` (8 bytes per word, word for code n at `+8*(n-1)`) types INPUT, DOSCAT, EDIT, LIST, NEW, PEEK, PR, POKE, CALL, CARD, DOSSAVE, DOSDEL, RUN, READ, RETURN with CNTL-A, D, E, G, N, O, P, Q, T, U, V, W, X, Y, Z.
- CRTC registers: table at `$C4E0` (`81 50 66 14 22 00 18 1B 00 08 48 08 00 00 00 00`), written through `$D800` (index) and `$D801` (data). Scroll = moving the start address (R12/R13) by 80 and blanking the new row.
- Open: `card n` vs `card sn`; whether the BASIC echoes CNTL-Q/CNTL-T; how `DOSCAT` is read.
- Update 2026-12-05: `card sn` is `CARD Sn` (S = slot letter), see `COMX_expansion_box_analysis.md`.
