# COMX BASIC V1.00 - memory dumps taken with PEEK in Emma (2026-12-04)

Programs: `COMX_numbers_test.bas`, `COMX_arrays_test.bas`, `COMX_frames_test.bas` (with `_keyfile.txt`). All TESTED in the Emma emulator, not on a real machine. Dumps are decimal PEEK values.

## Numbers (COMX_numbers_test)
- Program text from `$440C` (line 10 `A=1.5: B=100: C=-2: D=.1`): `0 10 | 56 | D1 41 CC | D3 81 40 00 00 | CD | D1 42 CC | D2 00 00 00 64 | CD | D1 43 CC C9 D2 00 00 00 02 | CD ...`. Line number big-endian; `$D1` + letter = variable; `$CC` = `=`; `$CD` = `:`; `$C9` = minus; `$D2` + 4 bytes = integer constant; `$D3` + 4 bytes = floating point constant.
- Floating point variables A-H at `$4300` (4 bytes each): 0 = `0 0 0 0`; 1 = `129 0 0 0`; -1 = `129 128 0 0`; 2 = `130 0 0 0`; 0.5 = `128 0 0 0`; 100 = `135 72 0 0`; 3.14159 = `130 73 15 208`; -0.1 = `125 204 204 205`. Format: exponent (excess 128, value = 0.1fff..b x 2^(e-128), implied leading 1), then sign bit and 23 fraction bits.
- After `DEFINT H`, A-H hold integers: 0, 1, -1, 2, 300, 100000, -2, 65536 as 32-bit big-endian two's complement.

## Arrays and strings (COMX_arrays_test, DIM Q(3), A$="HELLO", B$="XY")
- Pointers: `$4292` = 17840 (`$45B0`, start of strings = end of arrays), `$4294` = 17823 (`$459F`, start of arrays); the pair at `$4299` read 1725, not an address (open question).
- Array record at `$459F` (17 bytes): header `81 14 0 1 3` (`Q`, 14, 0, 1, 3), elements `129 0 0 0`, `130 0 0 0`, `130 64 0 0`.
- Strings from `$45B0`: `65 0 6 72 69 76 76 79 13` (A$: letter, 0, length+1, HELLO, CR) then `66 0 3 88 89 13` (B$).
- `Q(3)` prints 3; `Q(4)` stops with error 2 at line 150 (and `Q(0)`, earlier test): subscripts run 1..n.

## Stack frames (COMX_frames_test, 56 bytes from `$BDFF` downward)
- Base: `1 10 | 16 108 | 28 100 | 66 162 | 25 95 | ...` (SCRT links, high byte first in the dump).
- Inside `FOR K=3 TO 4 STEP 2` the dump has 20 more bytes after the first six: `40 67 | 142 68 | 0 | 4 | 0 0 0 130 | 0 0 0 131 | 66 162 | 35 101 | 28 100`.
  Reading: variable address `$4328` (K; low byte first), text pointer `$448E` (low byte first), byte RE = 0, flags = 4, step 2.0 and limit 4.0 (exponent at the lower address), three SCRT links `$42A2`, `$2365`, `$1C64`.
- Inside a GOSUB 8 more bytes: `237 68 | 66 162 | 47 104 | 28 100`: return pointer `$44ED` (low byte first) and links `$42A2`, `$2F68`, `$1C64`.
- Sizes agree with the MEM measurements (20 and 8 bytes).

## Second round (2026-12-04, evening): pointers, array headers, constants, frame variants

**Pointers (COMX_arrays2_test, bytes `$4290-$42A0`)**: `6 213` at `$4290-$4291` are the tail of the RAM stub `$428E` (`D4 14 06 D5`); `$4292-$4293` (strings start), `$4294-$4295` (arrays start) and `$4299-$429A` (EOD) all read `70 28` (`$461C`, the end of the program) at the start; after three DIMs `$4292` and `$4299` read `70 111` (`$466F`) while `$4294` stayed `70 28`; after `A$="HELLO"` `$4299` read `70 120` (`$4678`, +9). `$4296-$4298` = `0 0 0`; `$429B` = 33, then 35; `$429D` = 0; `$429E` = 68 (`$44`); `$429F` = 212 (`D4`, trampoline); `$42A0` = 40. The 1725 of the first test is not reproduced (probably a misreading of the screenshot).

**Array headers**: X(1) `88 6 0 1 1`; Y(10) `89 42 0 1 10`; Z(2,3) `90 26 0 2 3`; integer W(2) `87 10 0 1 2` (letter, length-3, 0, number of dimensions, size of the last dimension). `Z(1,1)` is the first element. Elements are not cleared by DIM: W(1) held `76 76 79 13` (the end of the old string HELLO).

**Constants (COMX_constants_test)**: `$D2` + 4 bytes (big-endian integer) for A=100, E=3, F=65536, G=100000, H=12345678, L=1000000000 and M=0 (`0 0 0 0`); `$D3` + 4 bytes (float) for 100.0, 1E2 (both `135 72 0 0`), .5, .25, 2.5E-3 (`120 35 215 10`) and 0.0 (`0 0 0 0`); `-5` is `C9 D2 0 0 0 5`. Rule: a point or an exponent makes the constant floating point. Line 30 `CLS` is `0 30 3 129 13`: the count byte (3) includes itself, the token and the CR.

**Frames (COMX_frames2_test)**: the byte after the text pointer is the sign of the step (0, or 128 for STEP -1); the next byte is 4 for a floating point loop variable and 8 for an integer one; step and limit are stored in the type of the variable (integer `0 0 0 2`, float `130 0 0 0`); default step = `129 0 0 0`. `$4298` and `$429D` read 0 after the loops. The three trailing links are `$42A2` (the `D5` of the trampoline `$429F`), a point in the handler and `$1C64` (the dispatcher after `CALL $429F`).

## Third round (COMX_arrays3_test, 2026-12-04)
- DIM B(100): header `66 146 1 1 100` = letter, length - 3 = 402 as 16-bit little-endian (146 + 256 x 1), one dimension, size 100.
- Z(2,3) filled with I*10+J: elements `132 48 0 0` (11), `132 64 0 0` (12), `132 80 0 0` (13), `133 40 0 0` (21), `133 48 0 0` (22), `133 56 0 0` (23): row by row, the last subscript runs fastest.
- X(2) after DEFINT X: X(1) = 1.5 (`129 64 0 0`) printed -2126512128 = 0x81400000 as a signed integer: existing arrays are reinterpreted, not converted.
- `$429B` is the print column counter (4 after `P 0 `, 6 after `TAB 0 `, 8 after `AFTER 0 `); `$4298` = 0 and `$429D` = 0 again.
