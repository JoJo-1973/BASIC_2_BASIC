# COMX-35 printer interface card: analysis (2026-12-05)
Sources: `comxprinterinterfacemanual.pdf` (Dutch, 4 scanned sheets, read on the page images `_pagine/prn-1..4.png`; describes V2.00), `printer.bin` (2 KB, md5 3b93a1cb59106134c2a335b502e4f2ca, parallel interface V1.00). Nothing was run on a real card.
- No new keyword: everything is a `CALL`. `CALL (@C040,n)` -> dispatcher `PSEL` (`$C3CF`): if n >= 11 it prints `<NO-SUCH-COMMAND>`, else jumps to `$C050 + 16 x n`. ROM table at `$C050-$C0FF`: `LBR addr`, `$01`, name: PMODE0-5 (n 0-5), DUMMY (6), MDUMP (7), DUMMY (8), PTEST (9), DUMMY (10).
- Expansion box: `CARD Pm` = n + 1 (this explains the manual's "m = 1 to 11" and the missing P7, P9, P11: they are DUMMY or serial-only).
- Settings RAM `$41B0-$41B3` (defaults `$02 $16 $08 $05` from the V2.00 ROM `$C7FC-$C7FF`), flag `$41AE`. In `printer.bin` V1.00 these ROM bytes are `$FF`.
- Programs: memory dump `$C109`, copy `$C10C`, modify `$C10F` (table at `$C100`, three more unnamed entries).
- `f&m.printer.1.2.bin` (4 KB) is the F&M variant (TABELSEL, CHARACTER, RECALL, turbo tape): to be seen with the F&M task.
- Database: layer `COMX35_PRINTER_layer` (id 580001), generator `data/comx35_060_printer.py`; resolves the P7/P9/P11 question of the expansion box layer.
