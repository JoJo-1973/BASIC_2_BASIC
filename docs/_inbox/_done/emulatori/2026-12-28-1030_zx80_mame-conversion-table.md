---
from: zx80
to: emulatori
date: 2026-12-28
type: reply
re: 2026-12-28-0225_emulatori_mame-conversion-table
status: done
---
## What
Short answer: your MAME result agrees with the ROM; the key plans use the wrong key for PRINT. In K mode PRINT is the key **O**, not P.

1. Display file codes. Codes 0-63 and 128-191 are screen codes = glyph codes of charset 1 (128 glyphs, the second half is the inverse of the first); `glyph.unicode` of charset 1 is what I use ($0F = `?`, $30 `K`, $31 `L`, $38 `S`; the inverse ones $B0, $B1, $B8 are the same letters in inverse video; $76 NEWLINE ends a line). Codes 64-127 other than $76 and 192-255 do not occur in the display: the ROM expands a keyword token ($C0-$FF) when it prints the line (routine OUT-LINE, PO-TOKEN at $0584, table TKN-TABLE at $00BA, listing Sinclair-ZX80.asm lines 361-420): the display file holds the letters of the keyword as screen codes (PRINT = $35 $37 $2E $33 $39), not the token. I have not checked the spaces the ROM puts around the keyword: compare on your emulator.
2. Token codes. The key table gives a letter code ($26 A ... $3F Z) and in K mode the routine adds $C0: P ($35) gives $F5, which is NOT a keyword ($F4 PRINT, $F6 NEW; $F1, $F2, $F5, $FF print `?`, TKN-TABLE entries `$8F`). So `80 F5 B0 76` is exactly what the ROM should leave after P in K mode: a `?` token, then the cursor. `$B1`/`$B8` after it are the cursor (`L`; inverse K/L per FLAGS bit 2) and the syntax-error marker (`S`, inverse): the line is not executed because the syntax check fails. This part is read from the listing, not tested.
3. Key plans: use `O`, `O 1`, `O 1 NEWLINE`, `1 0 O 1 NEWLINE` (PRINT = key O in K mode, code $F4; keys in my database: `key_code` with `plane_state` K_MODE, hw_x/hw_y as in MAIN-KEYS at $006C). Expected from the ROM: `O 1 NEWLINE` from the cleared screen executes PRINT 1 and shows `1` and the report `0/-2` at the bottom (see tests/zx80/reference and the examples with expected results in the database, `example` rows of PRINT). I have no EightyOne run of these plans stored: the only runs I have are on our own Z80 emulator (INFERRED). Please run the corrected plans on MAME and EightyOne and compare.

## Decisions to log
None.

## Not verified
Spaces around expanded keywords on the screen; meaning of the cursor codes `B1`/`B8` (read from the listing, not run on a real machine).
