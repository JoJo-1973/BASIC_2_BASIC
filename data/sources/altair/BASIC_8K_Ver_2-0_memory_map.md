# Altair 8K BASIC 2.0: memory layout and language

Derived from the disassembly `BASIC_8K_Ver_2-0.lst` of `8K BASIC Ver 2-0.tap`
(tool `tools/8080/mklst20.py`). Everything below is read from the code (INFERRED).
Nothing has been tested on an emulator. The names in capitals (TXTTAB, FRETOP…) are
working names borrowed from later Microsoft BASICs, not names from a MITS listing.

The readme says the tape is Dave Williams' copy. It supports the 88-SIO (rev 0 or 1)
and the 88-ACR, but not the 88-2SIO. The main difference from 3.0 is the
floating-point code, which 3.0 made twice as fast ("Computer Notes", August 1975, not
read here).

## 1. The tape

This tape is in the MITS checksum format. The 1.0 tape was a raw dump.

| Part | Content |
|---|---|
| leader | 7DH bytes |
| loader | the checksum loader (loaded by the bootstrap; not decoded here) |
| records | 26 records: `3CH`, count (00 = 256), address low, address high, data, checksum = sum of the two address bytes and the data, modulo 256 |
| end | zeros, then a record starting with `78H` |

All 26 checksums are correct. The image is contiguous: 0000H–1947H, 6472 bytes.
Unlike the 1.0 tape, it is the clean image as loaded, not a snapshot taken after cold
start, so the RAM area is all zeros.

## 2. Overall map

| Address | Content |
|---|---|
| 0000–0003 | `DI`, `JMP 178E` (cold start); after cold start the JMP points to 02FF (READY) |
| 0008–003F | RST 1–7 entry points (table below) |
| 0040–0042 | `JMP`, operand rewritten by RST 5 (its return address) |
| 0043–0048 | end of RST 6 |
| 0049–0078 | function dispatch table, SGN…MID$ (24 words) |
| 0079–008D | operator table: precedence byte + routine for `+ - * / ^ AND OR` |
| 008E–016B | reserved word table (68 words, last character with bit 7 set, ends with 00) |
| 016C–01A1 | statement dispatch table, END…NEW (27 words) |
| 01A2–01C5 | error codes (18 × 2 letters) |
| 01C6 | `,` placed before the buffer (used by INPUT) |
| 01C7–020E | BUF: input buffer, 72 bytes |
| 020F–025D | interpreter variables (section 4) |
| 025E–027A | messages ` ERROR`, ` IN `, `CR LF OK CR LF`, `CR LF BREAK` |
| 027B–169E | interpreter, floating-point package and string package included |
| 169F–1720 | COS, SIN, TAN and their constants (optional) |
| 1721–177D | ATN and its coefficients (optional) |
| 177E–1947 | cold-start code and messages (overwritten by the program) |

| RST | Use |
|---|---|
| 1 | syntax check: the byte after the RST is the expected character or token; mismatch → SN |
| 2 | CHRGET: next character skipping spaces; C flag for a digit, S flag for end of line or `:` |
| 3 | output a character |
| 4 | compare HL with DE |
| 5 | push the word at (HL), HL += 2 (1.0 used RST 7 for this) |
| 6 | floating-point operation: the 2 bytes after it are the routine |
| 7 | `RET` (not used) |

A `CALL GETSTK` (02A7) is followed by one byte, the number of stack bytes needed:
18 for FOR, 6 for GOSUB, 2 for each nested evaluation, 8 for each pending operator.

### Cold start (178E)

1. If bit 6 of the front-panel switches (`IN 0FFH`) is set, the console status tests at
   04DC, 04E7 and 05D2 are patched: input ready becomes bit 20H, output ready bit 02H,
   both active high (the original tests bit 01H and bit 80H active low). The readme
   mentions SIO rev 0 and rev 1; which revision each setting matches is not stated by
   the code.
2. `MEMORY SIZE`:
   - empty answer → memory test from 1948H upward (write 37H, read it back) until it
     fails;
   - a number → that value;
   - `A` → prints `WRITTEN (&COPYRIGHTED) BY BILL GATES & PAUL ALLEN & MONTE DAVIDOFF`
     and starts the cold start again.

   The result goes into MEMSIZ.
3. `STRING SPACE`: an empty answer gives 200 bytes (word at 18FB). STRBOT = MEMSIZ −
   answer; OM if that does not fit.
4. `WANT SIN-COS-TAN-ATN`:

| Answer | Byte 00 at | TXTTAB | Dispatch entries set to FC (02CF) |
|---|---|---|---|
| `Y` | 177E | 177F | none |
| `A` | 1721 | 1722 | ATN |
| `N` | 169F | 16A0 | COS, SIN, TAN, ATN |

   Any other answer repeats the question. In every case the cold-start code is
   overwritten by the program. In 1.0, answering Y kept it in memory.
5. Prints ` BYTES FREE`, then `ALTAIR BASIC VERSION 2.0` and `[EIGHT-K VERSION]`. Sets
   the vector at 0309 and RST 0 → READY.

## 3. Program and data area

```
TXTTAB-1  00
TXTTAB    program lines (link, line number, text, 00) ... 0000 end link
VARTAB    simple variables, 6 bytes each (numbers, strings, functions)
ARYTAB    arrays
STREND    free memory
   ...    CPU stack, growing down from STKTOP
STRBOT    string space: strings are allocated downward from MEMSIZ;
FRETOP    FRETOP is the lowest string in use
MEMSIZ    top of memory
```

- OM is raised when STREND + the requested room would come within 22 bytes of the
  stack pointer (MEMCHK, 02B7).
- 2.0 has no sentinel at STREND, unlike 1.0. GETSTK checks the stack room before
  FOR, GOSUB and expression evaluation.

### Program line

| Bytes | Content |
|---|---|
| 2 | link to the next line (little-endian); 0000 ends the program |
| 2 | line number (little-endian), 0–65529 (larger numbers give SN: limit 6552 before × 10) |
| n | crunched text: reserved words as tokens 80H + index |
| 1 | 00 |

As in 1.0, entering a line moves memory and then rebuilds all the links (0368).

## 4. Interpreter variables (020F–025D)

| Address | Name | Use |
|---|---|---|
| 020F | CTLOFG | output suppressed when not 0; CTRL-O (0FH) typed on input toggles it |
| 0210 | TTYPOS | terminal column (POS); new line at column 72 |
| 0211 | DIMFLG | set by DIM |
| 0212 | VALTYP | type of the last expression: 0 numeric, 1 string |
| 0213 | DORES | crunch flag (DATA) |
| 0214 | MEMSIZ | top of memory |
| 0216 | TEMPPT | next free temporary string descriptor |
| 0218–0223 | TEMPST | 3 temporary descriptors of 4 bytes |
| 0224–0227 | DSCTMP | descriptor being built |
| 0228 | STRBOT | bottom of the string space |
| 022A | FRETOP | lowest string in use; strings grow downward from MEMSIZ |
| 022C | — | text pointer saved by the evaluator |
| 022E | DATLIN | line of the DATA being read (a bad item gives SN in that line) |
| 0230 | SUBFLG | 64H while FOR or DEF FN read a name (no arrays allowed) |
| 0231 | FLGINP | INPUT / READ flag |
| 0232 | SAVTXT | text pointer of the current statement; LET leaves the variable address here, and FOR reads it |
| 0234 | — | text pointer saved by the evaluator |
| 0236 | CURLIN | current line number, FFFFH in direct mode |
| 0238 | OLDLIN | line where STOP, END or BREAK happened (for CONT) |
| 023A | OLDTXT | text pointer for CONT; 0 = cannot continue (error CN) |
| 023C | STKTOP | initial stack pointer |
| 023E | TXTTAB | start of program |
| 0240 | VARTAB | start of simple variables |
| 0242 | ARYTAB | start of arrays |
| 0244 | STREND | end of arrays, start of free memory |
| 0246 | DATPTR | DATA pointer (RESTORE: TXTTAB − 1) |
| 0248–024B | FAC | floating-point accumulator |
| 024C | FACEXT | extension byte |
| 024D–025D | — | work bytes of the arithmetic (second operand, products, TAN, RND…) |

## 5. Numbers, variables and strings

### Number format

A number takes 4 bytes, the same in memory and in FAC:

| Byte | Content |
|---|---|
| 0 | exponent, excess 80H (00H = the number is zero) |
| 1–3 | mantissa, 24-bit two's complement, most significant byte first |

value = mantissa / 2^23 × 2^(exponent − 80H). This is not MBF. The layout is that of
1.0, except that 1.0 stores the exponent as a signed byte. Examples: `81 40 00 00` = 1,
`7F 80 00 00` = −0.5, `80 58 B9 0C` = LN 2. All the constant tables decode to the
expected values: see the listing. On the stack (PUSHF) the order is mantissa middle,
mantissa low, exponent, mantissa high, as in 1.0.

### Simple variables (6 bytes, VARTAB to ARYTAB)

| Bytes | Content |
|---|---|
| 1 | second character of the name (letter or digit, 00 if none); bit 7 set for a string variable (`$`) |
| 1 | first letter |
| 4 | value: a number, a string descriptor, or a user function |

- Names: a letter, optionally followed by a letter or a digit. Further letters and
  digits are skipped, so only two characters count.
- A variable is created with value 0 (or an empty string) the first time it is met.
- **Functions (DEF FN)** are stored in the same area, and their 4 bytes are: pointer to
  the expression text, then address of the parameter variable. In the code the name
  of the function seems to be encoded like that of a simple variable (the `ORI 80H` at
  0C42 is overwritten before it is used). If so, FNA and the variable A would share
  the same slot: **da verificare**.
- DEF is not allowed in direct mode (ID). Calling an undefined function gives UF.

### String descriptor (4 bytes)

| Byte | Content |
|---|---|
| 0 | length, 0–255 (longer: LS) |
| 1 | not used |
| 2–3 | address of the characters (little-endian) |

- A string variable holds its descriptor.
- The characters are in the string space, or directly in the program text for a
  literal that is assigned.
- Three temporary descriptors (TEMPST) hold intermediate results. A fourth one gives
  ST ("formula too complex").
- When the string space is full, the garbage collector compacts it (GARBAG, 0E03).
  OS follows if it is still full.

### Arrays (ARYTAB to STREND)

| Bytes | Content |
|---|---|
| 2 | name, as for the simple variables (bit 7 of the second byte for strings) |
| 2 | size of the rest of the entry in bytes |
| 1 | number of dimensions |
| 2 × dims | number of elements of each dimension (little-endian) |
| 4 × elements | elements: numbers or string descriptors |

- Arrays can have several dimensions.
- Without DIM an array is created with 11 elements (0–10) in each dimension used.
- DIM of an existing array gives DD; a subscript out of range gives BS.

## 6. Stack frames

| Structure | Bytes | Layout from SP upward |
|---|---|---|
| FOR | 18 | unused, marker 81H (FOR token); variable address (2); flags, sign of STEP; STEP (4); limit (4); line number (2); text pointer at the end of the FOR statement (2) |
| GOSUB | 6 | unused, marker 8CH (GOSUB token); line number (2); text pointer after GOSUB (2) |

The numbers in the FOR frame use the stack order given above. The FOR layout is that
of 1.0; only the marker values change, because the tokens changed. The behaviour
differs from 1.0 (FNDFOR, 027B, walks the FOR frames):

- **FOR** looks for an open loop on the same variable and removes it, together with
  everything above it, before pushing the new frame (1.0 always opened a new loop).
- **NEXT** with a variable removes the inner loops until it finds that variable's
  frame (NF if there is none). NEXT without a variable takes the innermost loop.
  After a NEXT, `,` continues with the next variable (`NEXT I,J`).
- **RETURN** removes the open FOR frames and then needs a GOSUB frame (RG otherwise).
  In 1.0 an open FOR inside the subroutine gave RG.
- Depth: limited only by memory (GETSTK → OM).

## 7. Errors

Table at 01A2. The error number in E is the offset of the code in the table. The
message is `?` + code + ` ERROR`, plus ` IN ` + line when not in direct mode, then
`OK`.

| E | Code | Raised at | Condition seen in the code |
|---|---|---|---|
| 00 | NF | 02D5 | NEXT without a matching FOR frame |
| 02 | SN | 02CC | syntax; also a bad DATA item when READ meets it (reported in the DATA line) |
| 04 | RG | 06E5 | RETURN without a GOSUB frame |
| 06 | OD | 090E | READ past the last DATA |
| 08 | FC | 02CF | USR (default), SIN/COS/TAN/ATN removed at cold start, integer argument negative or ≥ 32768, … |
| 0A | OV | 113D | floating-point overflow |
| 0C | OM | 02C1 | no room for lines, variables or arrays, or the stack would be too deep |
| 0E | US | 06D7 | GOTO, GOSUB, … to a line that does not exist |
| 10 | BS | 0C90 | array subscript out of range |
| 12 | DD | 0C50 | array dimensioned twice |
| 14 | /0 | 119F | division by zero |
| 16 | ID | 0C2A | INPUT or DEF in direct mode |
| 18 | TM | 02D2 | number where a string is needed, or the other way round |
| 1A | OS | 0DF8 | out of string space after garbage collection |
| 1C | LS | 0EF5 | string longer than 255 characters |
| 1E | ST | 0DAF | more than 3 temporary strings |
| 20 | CN | 0615 | CONT when the program cannot be continued |
| 22 | UF | 0C04 | FN of a function that has not been defined |

## 8. Language features seen in the code

- **Statements** (27): END FOR NEXT DATA INPUT DIM READ LET GOTO RUN IF RESTORE GOSUB
  RETURN ON REM STOP OUT NULL WAIT POKE PRINT DEF CONT LIST CLEAR NEW.
- **Functions** (24): SGN INT ABS USR FRE POS LOG EXP SQR RND COS SIN TAN ATN INP
  PEEK LEN STR$ VAL ASC CHR$ LEFT$ RIGHT$ MID$.
- **Other reserved words**: TAB( TO SPC( FN THEN NOT STEP.
- **Operators**: `+ - * / ^`, AND, OR, NOT, and the relational operators `< = >` with
  their combinations. Relational operators work in any expression (value −1 or 0)
  and also compare strings. `+` joins strings.
- **Precedence** (table at 0079): `^` 7FH, unary minus 7DH, `* /` 7BH, `+ -` 79H,
  relational 64H, NOT 5AH, AND 50H, OR 46H.
- **Changes from 1.0:**
  - new: NEW (instead of SCRATCH), CONT, DEF FN, string variables and functions,
    multi-dimensional arrays, PEEK/POKE, INP/OUT/WAIT, NULL, FRE, POS, SQR, TAN,
    SPC(, the `OK` prompt;
  - BREAK: CTRL-C, checked before every statement;
  - CTRL-O suppresses the output;
  - INPUT can show a prompt string (`INPUT "TEXT";A`) and is refused in direct mode;
  - a bad value gives `?REDO FROM START`, extra values give `?EXTRA IGNORED`;
  - an empty answer to INPUT stops the program like END: no message, and CONT can resume it.
- **Input line**: up to 71 characters, then BEL; `_` deletes, `@` cancels the line;
  control characters and codes from 7DH up are ignored.
- **PRINT**: zones of 14 columns; a `,` past column 56 starts a new line. A number that
  does not fit on the line starts a new line. Numbers are followed by a space.
- **LIST** `[n]` lists from line n to the end.
- **RUN** `[n]`.
- **USR** jumps to FC until the program changes its dispatch entry (at 004F).
