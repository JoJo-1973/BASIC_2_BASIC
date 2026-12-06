# Altair BASIC 1.0 — memory layout

Derived from the disassembly `BASIC_Ver_1-0.lst` of `BASIC Ver 1-0.tap`
(patched deramp.com image, see the listing header). Everything below is read
from the code. Names in capitals (TXTTAB, VARTAB…) are working names borrowed
from later Microsoft BASICs, not names from a MITS listing. RAM values quoted
"on tape" come from a memory snapshot taken after cold start, so they are
leftovers, not initial values.

## 1. Overall map

| Address | Content |
|---|---|
| 0000–0042 | RST 0–7 entry points and their short routines |
| 0043–0044 | operand of the JMP at 0042, rewritten by RST 7 (return address) |
| 004B | USR vector: `JMP 0870` (error FC) unless the user patches it |
| 004E–005F | relational codes for `< = >`, then arithmetic operator table (precedence byte + routine address) |
| 0060–00EA | reserved word table (43 words, last character with bit 7 set, ends with 00) |
| 00EB–00FE | function dispatch table SGN…ATN (10 words) |
| 00FF–0128 | statement dispatch table END…SCRATCH (21 words) |
| 0129–013D | messages `" ERROR IN "` and `CR LF "READY" CR LF` |
| 013E–0157 | two-letter error codes (13 entries) |
| 0159–019F | BUF: input line buffer, 70 characters + terminator |
| 01A8–01B3 | ECHO: echo routine used by the keyboard input |
| 01B4–01E2 | interpreter variables (section 3) |
| 01E3–0F9E | interpreter (always resident), floating-point package included |
| 0F9F–1014 | COS, SIN and their constants (optional) |
| 1015–107D | ATN and its coefficients (optional) |
| 107E–117D | cold-start code and messages (`MEMSIZ`, `WANT SIN-COS-ATN?`, `BYTES FREE`, `8080 BASIC VER 1.0`) |
| TXTTAB… | program text, then variables, arrays, free memory, stack (section 2) |

### The SIN-COS-ATN question

At cold start the program area begins over the code the user gives up:

| Answer | Byte 00 written at | TXTTAB | Disabled dispatch entries (→ 0870, error FC) |
|---|---|---|---|
| `Y` | 117E | 117F | none (the cold-start code stays in memory, unused) |
| `A` | 1015 | 1016 | ATN (00FD) |
| anything else | 0F9F | 0FA0 | COS (00F9), SIN (00FB), ATN (00FD) |

On the tape TXTTAB = 117F, so the snapshot was taken after a `Y` answer.

Cold start also rewrites the JMP at 0000 to point to 0216 (warm start,
"READY"). The MEMSIZ answer sets MEMTOP to the number typed minus 1. If the
answer is not a number, MEMTOP is read from the word at 114A: 1770H, i.e. the
top of a 6000-byte memory. No routine writes that word (the cold-start stack
starts at 114A and grows below it), so it is the built-in default. The
accompanying PDF says BASIC 1.0 needs "at least 6K or so" of RAM.

## 2. Program and data area (bottom to top)

```
TXTTAB-1  00
TXTTAB    program lines ............................
          0000                      end-of-program link
VARTAB    simple variables, 6 bytes each
ARYTAB    arrays
STREND    sentinel: 6 bytes FFH (section 6), then free memory
   ...
SP        CPU stack, growing down
MEMTOP    initial stack pointer
```

Out of memory (error 6, "OC") is raised in two ways: when a new line,
variable or array would bring STREND above SP − 12 (MEMCHK, 0990), and when
the stack has grown down over the sentinel at STREND (section 6).

### Program line

| Bytes | Content |
|---|---|
| 2 | link to the next line (little-endian); 0000 ends the program |
| 2 | line number (little-endian) |
| n | crunched text: reserved words as tokens 80H + 2 × index |
| 1 | 00 |

- Lines are kept in ascending order. A new line is inserted by moving memory
  up, then all links are rebuilt (0283).
- Entering or deleting a line runs CLEAR, so variables are lost.
- Line numbers are parsed with a limit check: largest accepted number 32759
  (3275 × 10 + 9, routine 0540).

### Simple variable (6 bytes)

| Bytes | Content |
|---|---|
| 1 | second character of the name (letter or digit), 00 if none |
| 1 | first character (letter) |
| 4 | value, floating point (section 4) |

- Names: one letter, optionally followed by a letter or a digit. Further
  alphanumeric characters are skipped, so only two are significant.
- Search is linear from VARTAB to ARYTAB.
- A new variable is created at ARYTAB, with value 0. The arrays move up by 6 bytes.
- There are no string variables: the name parser has no `$` handling and every
  variable holds one 4-byte number.

### Array

| Bytes | Content |
|---|---|
| 2 | name, same order as simple variables |
| 2 | size of the data in bytes |
| 4 × (n+1) | elements, floating point, zeroed at creation |

- One dimension only.
- An array used without DIM gets 11 elements (0–10, size 44 = 002CH).
- DIM A(n) allocates n + 1 elements.
- Re-dimensioning gives error 10 (DD). An index ≥ number of elements gives error 8 (BS).

## 3. Interpreter variables (01B4–01E2)

| Address | Name | Use | On tape |
|---|---|---|---|
| 01BD | TTYCOL | terminal column; line break at 70 | 09 |
| 01BE | DIMFLG | FFH while executing DIM | 00 |
| 01BF | RDFLG | 00H during INPUT, FFH during READ | 00 |
| 01C0 | LINPTR | pointer to the current / located line | 11CB |
| 01C2 | — | text pointer saved during expression evaluation | 11A0 |
| 01C4 | CURLIN | current line number, 0 in direct mode | 0000 |
| 01C6 | MEMTOP | top of memory, initial SP | 15B2 |
| 01C8 | TXTTAB | start of program | 117F |
| 01CA | VARTAB | end of program, start of simple variables | 1187 |
| 01CC | ARYTAB | start of arrays | 1187 |
| 01CE | STREND | end of arrays, start of free memory | 1187 |
| 01D0 | DATPTR | DATA pointer; RESTORE sets it to TXTTAB | 117E |
| 01D2–01D5 | FAC | floating-point accumulator | |
| 01D6 | FACEXT | extra mantissa byte for rounding | |
| 01D7–01DC | — | second operand and work bytes of FADD/FMUL/FDIV | |
| 01DD–01E0 | — | temporary number (POLY argument); also the powers-of-ten pointer while printing | |
| 01E1–01E2 | — | pointer into a coefficient table (POLY) | |

The tape image ends at 117F, so the 8-byte program the snapshot points to
(117F–1186) is not on the tape.

## 4. Number format

Altair BASIC 1.0 does **not** use Microsoft Binary Format. A number takes
4 bytes, identical in memory and in FAC:

| Byte | Content |
|---|---|
| 0 | exponent, signed byte (two's complement) |
| 1–3 | mantissa, 24-bit two's complement, most significant byte first |

value = mantissa / 2^23 × 2^exponent. Normalised numbers have
|mantissa / 2^23| in [0.5, 1). Zero has a zero mantissa.

| Bytes | Value |
|---|---|
| 01 40 00 00 | 1 |
| 00 40 00 00 | 0.5 |
| FF 80 00 00 | −0.5 |
| 04 50 00 00 | 10 |
| 00 58 B9 0C | 0.6931472 = LN 2 |
| 01 5A 82 7A | 1.414214 = SQR 2 |
| 01 64 87 ED | 1.570796 = π/2 |

Integers are converted by placing them in the mantissa with exponent 15
(routine at 0B96). The printing routine also uses six 24-bit integer powers of
ten (100000…1) at 0F8D. All constant tables are decoded in the listing.

## 5. Error codes

Table at 013E. The error number in register E selects entry E−1. The
message is `?` + code + `" ERROR IN "` + line number. Every code is raised
somewhere in the program (`MVI E,n` before a jump to ERROR, 01E5):

| E | Code | Raised at | Condition |
|---|---|---|---|
| 1 | SN | 0561 | syntax: RST 1 mismatch, bad name, bad token, line number > 32759 |
| 2 | RG | 05D4 | RETURN without a GOSUB frame on the stack |
| 3 | OD | 0734 | READ past the last DATA |
| 4 | FC | 0870 | USR not patched, SIN/COS/ATN removed at cold start, LOG of a number ≤ 0 |
| 5 | OV | 01E3 | floating-point overflow (also runs CLEAR) |
| 6 | OC | 0998, 04C8 | out of memory (MEMCHK) or stack overflow (sentinel) |
| 7 | US | 05B8 | GOTO/GOSUB to a line that does not exist |
| 8 | BS | 0936 | array index out of range |
| 9 | FN | 075E | NEXT names a variable different from the one of the innermost FOR |
| 10 | DD | 092D | array dimensioned twice |
| 11 | /0 | 0A79 | division by zero |
| 12 | NF | 074C | NEXT without a FOR frame on the stack |
| 13 | NP | 0584 | RUN with no program in memory |

The codes are those in the table. The meanings in the last column come from the conditions,
not from a manual. The byte at 0158, between the table and BUF, is not used.

## 6. Execution and stack frames

- **Statement loop** (NEWSTT, 04AC). Before every statement the interpreter checks
  that the first 4 sentinel bytes at STREND are still FFH. CLEAR and DIM write
  6 FFH bytes there. If the stack has overwritten them, error 6 follows.
- **Dispatch.** A byte below 80H starts an implicit LET. A statement token T
  (80H–A8H) jumps through the word at 00FF + (T − 80H). Any other token gives SN.
- **Statements and lines.** CHRGET (RST 2) returns the S flag for both end of
  line (00) and `:`. After a statement, 00 moves to the next line and `:`
  continues on the same line, so `:` separates statements. IF…THEN accepts a
  line number (an implicit GOTO) or a statement.
- **GOSUB frame**, 6 bytes on the CPU stack: marker 98H (the GOSUB token),
  line number of the GOSUB, text pointer after it. RETURN checks the marker.
- **FOR frame** on the CPU stack, marker 82H (the FOR token). It holds the loop
  variable address, the TO limit and the STEP value (4-byte numbers), the sign
  of STEP, the line number and the text position of the loop. Without STEP the
  value is 1 (constant at 0CF2). NEXT checks the marker (NF) and the variable
  (FN). When the loop ends, the frame is removed. The exact byte order of the frame
  was not traced.
- **Errors** reset SP to MEMTOP, so all open FOR and GOSUB frames are discarded.

## 7. Language features seen in the code

- 21 statements: END, FOR, NEXT, DATA, INPUT, DIM, READ, LET, GOTO, RUN, IF,
  RESTORE, GOSUB, RETURN, ON, REM, STOP, PRINT, LIST, CLEAR, SCRATCH. REM is
  the same routine as DATA, STOP the same as END.
- Other reserved words: TAB(, TO, THEN, STEP. Operators: `< = > + - * / ^`.
- Relational operators are built from any combination of `<`, `=`, `>`
  (bit mask table at 004E: 01, 02, 04), so `<=`, `>=`, `<>` and their reversed
  forms are all accepted.
- 10 functions: SGN, INT, ABS, LOG, EXP, RND, USR, COS, SIN, ATN. There is no SQR.
- ON accepts only GOTO (the syntax check after ON expects the GOTO token).
- Numbers only: no string variables. Variable names have 2 significant
  characters. Arrays have one dimension, 11 elements by default.
- Line editing: `_` deletes the last character, `@` cancels the line.
  Input lines are up to 70 characters, and output wraps at column 70.
- Numbers are printed with 6 significant digits, with E format for large and small values (constants at 0F81; exact limits not traced).
- Prompt `READY`. INPUT prints `?` and a further `?` when more values are needed.

## 8. The 2SIO tape ("BASIC Ver 1-0 for 2SIO.tap")

The tape has the same length as the main one and differs in 24 bytes, all of
them for the console hardware. The reserved words, tables, messages and
interpreter are identical.

| Address | Change |
|---|---|
| 01A8 (ECHO), 03D4 (OUTCHR), 03F1 (INCHR) | ports 00H/01H → 10H/11H. The ready bits change (transmit 80H → 02H, receive 01H) with JNZ → JZ, because the 88-SIO status bits are active low and the 6850 bits are active high. |
| 113A–1144 | new routine in the cold-start work bytes: `MVI A,03H / OUT 10H` (6850 reset), `MVI A,11H / OUT 10H` (serial mode), `JMP 068DH` |
| 1087 | `CALL 068DH` → `CALL 113AH` |

According to the accompanying PDF, both this variant and the 88-SIO rev 1
patch of the main tape were made by the archive's curator. They are not MITS versions.
