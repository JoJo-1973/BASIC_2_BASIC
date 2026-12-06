# COMX BASIC V1.00: syntax draft from the Introduction manual ver2 (2026-12-04)

First pass for work package 1 of `COMX_database_insertion_plan.md`. Source: OCR text of ver2 chapters 2.3-2.4 and 5 (the printed page numbers are in the text, e.g. p. 100 = EXIT, FOR). **Every form must be confirmed on the page image** (OCR slips: `1` for `l`, `?` for `$`, spaced digits). Evidence MANUAL. "ROM errors" = codes raised by the handler (`COMX_BASIC_V1.00_handlers.csv`, INFERRED); the code numbers are those of manual appendix A.1.

Notation: `[ ]` optional, `expr` numeric expression (integer or floating point), `sexpr` string expression, `var` variable, `|` alternatives.

## Control statements (manual 5.7)
| Entry | Forms | Notes (manual) | ROM errors |
|---|---|---|---|
| END | `END` | stops the program, returns to direct mode; may appear anywhere | none seen |
| EXIT | `EXIT expr` | branch to line `expr`, **leaving** one level of FOR/NEXT or GOSUB nesting (clears the stack); error 10 if not inside a FOR or GOSUB | 10 (appendix) |
| FOR | `FOR var = expr1 TO expr2 [STEP expr3]` | the variable mode (integer/real) sets the mode of the three expressions; STEP defaults to 1; sign test with zero positive; NEXT without var allowed | 11, 12 |
| NEXT | `NEXT [var]` | with `var`, it must match the last FOR (error 26) | 26 (appendix) |
| GOSUB | `GOSUB expr` | return address kept on the stack, nesting limited by memory; error 13 stack overflow | 13 |
| RETURN | `RETURN` | returns to the statement after the last GOSUB | none seen |
| GOTO | `GOTO expr` | computed line number allowed (`GOTO A+B`, `GOTO 100*(A-B)`); error 46 if the line does not exist | to scan |
| IF | `IF sexpr <> sexpr [THEN] stmt` ; `IF expr relop expr [THEN] stmt` | relop `= <> > < >= <=`; strings: only `=` and `<>`; the mode of the first expression sets that of the second; **THEN is optional**; what follows THEN must be an executable statement (`IF A>N THEN 200` is wrong, `THEN GOTO 200` or `IF A>B GOTO 200` is right); several IFs can be chained; the manual's `IF A$ = "LIST" LET B=3 : GOTO 100` shows several statements after the condition | 16, 47 (appendix) |
| WAIT | `WAIT (expr)` | delay of `expr` x 16000 CPU clocks (about 8 ms per unit); written with parentheses in the examples | to scan |

## Command statements (5.8)
| Entry | Forms | Notes | ROM errors |
|---|---|---|---|
| CLD | `CLD` | erases all strings and arrays (resets their pointers) | none seen |
| CLS | `CLS` | clears the screen **from the current cursor position** | none seen |
| CPOS | `CPOS (expr, expr)` | row 0-23, column 0-39; used with CLS, PRINT, SHAPE | to scan |
| EDIT | `EDIT expr` | opens line `expr` for character editing (section 3.11) | to scan |
| EOD / EOP | `EOD`, `EOP` | print the hexadecimal address of the end of the data space / of the program (printed with a leading marker for hex) | none seen |
| FORMAT | `FORMAT [N]` | field size of numeric output, 1 to 15; `FORMAT 0` or none = off; too wide a number prints N asterisks (negative: `-` and N-1 asterisks). Token `$B3`; **not in the manual's keyword index** (to check) | to scan |
| LIST | `LIST` ; `LIST expr` ; `LIST expr, expr` | a non-existent line number lists from the next existing one | 23 |
| NEW | `NEW` | initialises BASIC, user space and data space; resets variables to floating point | none seen |
| RENUMBER | `RENUMBER [N]` | renumbers with increment 10; with `N`, first line and increment are N (shown modulo 256 above 256); prints `n COMP BR` = number of computed branches that cannot be renumbered; the GOTO targets known at renumber time are changed | 63, 64 |
| RUN | `RUN` ; `RUN expr` ; `RUN +` | `RUN` clears strings and arrays; `RUN expr` starts at line `expr` and keeps the data; `RUN +` converts GOTO/GOSUB targets to absolute addresses (faster; editing returns to the slow mode; a converted program must not be saved) | 46 (appendix) |
| TRACE | `TRACE expr` | non-zero: each executed line prints `TR(line)`; zero: off | to scan |

## Declaration statements (5.9)
| Entry | Forms | Notes | ROM errors |
|---|---|---|---|
| DEFINT | `DEFINT [var]` | variables and arrays from A up to `var` become integer; without `var` all become floating point and the statement must end the line (no colon after it); NEW resets to floating point; error 04 "illegal ending" | 4 (appendix) |
| DEFUS | `DEFUS expr` | start of user space moves to `expr` rounded down to a page, minimum `$4400` (below: "self-destruct"); destroys the program; PSAVE then saves from `$4200`; `DEFUS 4400` restores | to scan |
| DEG, RAD | `DEG`, `RAD` | angle unit for functions; RAD is the preset | none seen |
| DIM | `DIM var(expr[,expr]) [, ...]` | one or two dimensions; the mode follows the variable's DEFINT; redimension error; "RUN expr" does not clear arrays; error 02/03 | 3 |
| FIXED | `FIXED expr` | digits after the point, 0 to 6; above 6 it goes back to normal output; rounds | to scan |
| REM | `REM text` | only at the start of a line is guaranteed; rest of the line ignored | none |

## Data and I/O (5.10-5.11)
| Entry | Forms | Notes | ROM errors |
|---|---|---|---|
| DATA | `DATA item [, item]...` | items: expressions, variables, quoted strings (e.g. `DATA 2*A, A$(1), "HELLO", B`, `DATA SIN(45)`) | 31 |
| READ | `READ var [, var]...` | searches on for the next DATA; error 32 if none; strings with strings | 18, 19, 32 |
| RESTORE | `RESTORE` | pointer back to the first DATA | none seen |
| INPUT | `INPUT var [, var]...` ; `INPUT "text" var [, var]...` | prompt `?`; extra answers are kept for the next INPUT; **a string variable alone in the list** (one string name, no mixing); no delimiter before the first quote or after the last; the answer to `INPUT A$` is taken without quotes | 17, 19, 33 |
| PRINT / PR | `PRINT [item [sep item]... [sep]]` | `PR` is listed as PRINT; `,` = next multiple-of-8 column, `;` = no space; a trailing separator suppresses the line end; `TAB(expr)` and `CHR$(expr[, expr...])` only inside PRINT; each numeric item may be in a different mode | 30 |

## Machine code, functions and system (5.12-5.14, 2.3, 2.4, 3.12)
| Entry | Forms | Notes |
|---|---|---|
| CALL | `CALL (expr1 [, expr2 [, expr3]])` | machine routine at `expr1`, entered with R3 as PC, return with `D5` (SEP R5), not SCRT; free registers R8, RA, RC, RD, RE; `expr2` in R8, `expr3` in RA; RD = timing constant. Errors 36 (too many arguments) |
| USR | `USR (expr1 [, expr2 [, expr3]])` | like CALL, as a function: the result is the 32-bit integer R8 (low) + RA (high) |
| MEM | `MEM` | bytes left between the end of data and the stack, minus 256 |
| PEEK | `PEEK (expr)` | contents of an address, floating-point result |
| TAB | `TAB (expr)` | cursor to column `expr` (counted from column 0), PRINT only |
| MUSIC | `MUSIC (X, Y, Z)` | X note 1-7 (DO..TI; 0 = off), Y octave 1-8, Z amplitude 0-15 (one program text says 0-9: inconsistent); the note continues until replaced; `MUSIC (0,0,0)` stops |
| NOISE | `NOISE (Y, Z)` | Y range 1-8, Z amplitude 0-15; `NOISE (0,0)` off; error 71 |
| TONE | `TONE (X, Y, Z)` | X frequency (128 steps), Y octave 1-8, Z amplitude; continuous |
| VOLUME | `VOLUME (X)` | affects the sound commands issued afterwards; range 0-15 to check |
| COLOR | `COLOR (X)` | X = 1..12 (Table 2.3.1); default 12 |
| SCREEN | `SCREEN (X)` | X = 1..8 (Table 2.3.2); default 1 |
| CTONE | `CTONE (X)` | X zero = off, non-zero = colour-tone effect |
| SHAPE | `SHAPE (code, "hex")` | 18 hex digits (PAL) or 16 (NTSC) for the 9 or 8 rows; extra digits ignored |

## Functions (manual 5.4-5.5; printed pages 85-95, PDF pages 108-118)
| Entry | Form | Result type and notes (manual) |
|---|---|---|
| ABS | `ABS (expr)` | absolute value |
| ATN | `ATN (expr)` | arctangent in radians, floating point. The manual's example reads "TAN(0.7854) = TAN PI/3 = TAN 45": its slip (PI/4) |
| COS, SIN | `COS (expr)`, `SIN (expr)` | angle in radians (or degrees after DEG), floating point |
| EXP | `EXP (expr)` | e to the power, floating point (`EXP(6/3)` prints 7.3891) |
| LOG | `LOG (expr)` | natural logarithm, floating point (error 08 for a negative argument) |
| SQR | `SQR (expr)` | square root, floating point |
| INT | `INT (expr)` | integer part (truncates), **result stays floating point**; not INUM |
| INUM | `INUM (expr)` | converts to integer mode, **rounding** to the nearest whole number |
| FNUM | `FNUM (expr)` | rounds to the nearest whole number and converts to floating point; counterpart of INUM |
| MOD | `MOD (expr1, expr2)` | `expr1 - (expr1/expr2)*expr2` after converting both to integer; integer result; error 49 (wrong number of arguments) |
| PI | `PI` | 3.14159 |
| RND | `RND` ; `RND (expr)` | `RND` random floating point from 0 to 1; `RND(expr)` random **integer** from 0 up to but not including `expr`. (The list at the head of 5.4.1 says `RUN` for `RND`: a typo) |
| SGN | `SGN (expr)` | +1, 0 or -1 |
| ASC | `ASC (sexpr)` | code of the first character, floating point by default (integer after an integer function); error 01 |
| CHR$ | `CHR$ (expr [, expr]...)` | one character per expression; `CHR$(#41,#42,#43)` = "ABC"; usable in PRINT and (apparently) in assignments; error 37 |
| FVAL | `FVAL (sexpr)` | **evaluates the string as an expression** ("special to COMX-35"); limited to about 48 characters (beyond: data area clobbered); error 17 when executed directly |
| LEN | `LEN (string var)` | number of characters; the string must be defined (error 54); floating point by default; error 20 |
| MID$ | `MID$ (string var, expr1 [, expr2])` | substring from character `expr1` (counted from 1) of length `expr2`, or to the end if `expr2` is omitted; used to replace LEFT$/RIGHT$; error 25 |
| STR$ | (not in the manual read so far) | token `$ED` in the ROM; to check |

Other facts (5.2, 5.3, 5.5): numbers are 32-bit signed; floating point from -0.170141E39 to +0.170141E39 with six digits; integers -2147483647..2147483647, exact; a number typed without a point or `E` is an integer. Operators: unary minus and `^` first priority, `*` `/` second, `+` `-` third, left to right; relational `= <> < > <= >=`; logical `AND OR XOR NOT` (NOT with parentheses); strings up to 127 characters, `+` concatenates. Operators `#` (hex, 8 bits), `@` (hex, 16 bits) and `\..\` (binary) are described in the manual's number sections.

## Memory, operators, cassette, time and keyboard (manual 5.3, 3.13-3.16)
| Entry | Form | Notes (manual) |
|---|---|---|
| POKE | `POKE (expr1, expr2)` | writes the byte `expr2` at address `expr1`; "extreme caution"; with hex: `POKE (@1F23, #FF)` (the OCR shows `B1F23`: the `@` prefix is the 16-bit hex marker); error 29 wrong number of arguments |
| LET | `[LET] var = expr` | assignment; LET is optional; error 21 and 34 |
| Operators | see below | arithmetic, assignment, relational, logical, miscellaneous |
| PSAVE | `PSAVE` | saves the program from the start of user space (from `$4200`, machine code included) to tape: long high header tone, then pages of 256 bytes each with a short page-header tone, ends with a high note and a low tone |
| DSAVE | `DSAVE` | saves the data (numbers, strings, arrays) |
| PLOAD | `PLOAD` | loads a program; clears the whole user memory first; press PLAY, press CR at the high tone; if loading fails the original program should remain |
| DLOAD | `DLOAD` | loads the data after the existing program, overwriting existing data, and dimensions the saved arrays automatically; editing the program wipes the data |
| TIME | `TIME (expr)` | sets the "alarm clock": expr units, 50 per second (PAL; the manual elsewhere says 60 on NTSC) |
| TIMOUT | `TIMOUT (expr)` | when the time set by TIME has elapsed, jump to the subroutine at line `expr` (example: `TIMOUT(1000)`); RETURN comes back to the statement after TIMOUT; the clock can be re-set inside the subroutine. Token spelled `TIMOUT` in the ROM, `TIMEOUT` in the Superboard list |
| KEY | `KEY` | function: ASCII code of the key pressed (0 if none: `IF KEY=65 ...`) |
| JOYSTICK | (keys) | the joystick sends key codes read with KEY; the codes in the text are 135, 136(?), 137, 138, 139: one is inconsistent |

Operators (5.3): arithmetic `+ - * / ^` and unary minus; relational `= <> > < >= <=` (comparisons give true/false, not a number); logical `AND OR XOR NOT` (convert to integer first; the operand of NOT must be in parentheses; same priority as `+` and `-`); miscellaneous: `:` separates statements; `,` and `;` PRINT delimiters; `"` string delimiter; `(` `)` grouping; `\...\` 8-bit binary; `#` 8-bit hex; `@` 16-bit hex (`LET B=#F8: C=@1F3`, `IF A<>\10011010\ THEN GOTO 100`). Notes: `;` prints the next item directly after the last; `,` leaves eight spaces.

Keyboard control keys (3.15): CNTL C ignores the line being typed; CNTL R repeats the last statement; CNTL I / M / K / L move the cursor up / down / right / left; ESC stops program execution; RT key and reset as in section 1.4.

## Still to read or check
1. `STR$`, `CHAR`, `FORMAT` and the other ROM words absent from the manual; the `LET` forms (sections 3.x).
2. The page images of every table above (chapters 3 and 5), and the ver1 wording where the sections differ.
3. `CHAR` is **not** a keyword of V1.00 (the Superboard list names token `$D1` CHAR; the V1.00 token table has no word for `$D1`: its handler `$2C6A` looks like variable-reference code, an internal token; to confirm). `FORMAT` (`$B3`, handler `$32F0`, raises error 6) and `STR$` (`$ED`, handler `$246E`, raises error 9) are ROM words missing from the manual keyword index.
4. Confirm everything above on the page images; ver1 (older) wording for the sections that differ.

## ROM check: PRINT (handler `$2800`, read 2026-12-04, INFERRED from the disassembly)
- The loop at `$2800` ends the statement on CR (`$0D`) or `:` (`$CD`).
- String items are printed through the string path when the next token is a string variable (`$D7`), `MID$` (`$BA`), `CHR$` (`$B9`), a string constant (`$CF`) or `STR$` (`$ED`); `TAB` (`$BC`) moves the cursor; any other start is evaluated as a numeric expression (`$2849`).
- Separators: `,` (`$C2`) prints spaces up to the next column that is a multiple of 8 (`ANI $07` loop: matches the manual); `;` (`$C3`) prints nothing and sets bit `$20` of R8, which suppresses the line end at the end of the statement; CR or `:` ends the item list (`$288D`) and prints the line end unless that bit is set.
- Any other token raises error 30 (`CALL $1076` + `$1E`): manual A.1 "UNACCEPTABLE last character in PRINT statement" (consistent).
- Confirms the draft form `PRINT [item [sep item]... [sep]]`. `STR$` is a valid PRINT item in the ROM although the manual does not describe it.
- Errors per statement (ROM against manual A.1): see `COMX_BASIC_V1.00_errors_by_statement.md` (73 manual codes read in full; `LET` raises 59, which the manual lists as RESERVED).

## ROM check: IF (handler `$2600`, read 2026-12-04, INFERRED from the disassembly)
- The first token after IF decides the kind of comparison: a string variable (`$D7`), `MID$` (`$BA`), `STR$` (`$ED`) or `CHR$` (`$B9`) selects the string comparison, any other token the numeric one. **A string constant (`$CF`) is not in the list**: `IF "A" = A$ ...` would take the numeric path (to test: error or accepted).
- String comparison accepts only `=` (`$CC`) and `<>` (`$BF`); the other operators raise error 16 (manual: strings compared only with = and <>; consistent).
- `THEN` (`$C5`) is skipped if present (`$26B2`): optional, as the manual says. When the condition is false the rest of the line is skipped (not traced to the end).
- Not read yet in the ROM: FOR/NEXT/GOSUB/GOTO/LET internals; for these the forms rest on the manual plus the error sets of `COMX_BASIC_V1.00_errors_by_statement.md` (INFERRED where noted).

## ROM check: LET, FOR, NEXT, GOSUB, GOTO (read 2026-12-04, linear disassembly of the handlers, INFERRED, partial)
- **LET** ($2500): tests the string-variable token `$D7`, the numeric one `$D1`, then `$D6` (open parenthesis, a subscript), then `=`: array elements are valid targets of an assignment (the DB forms now include the optional subscript).
- **FOR** ($2300): after the variable the handler tests `$D6` (parenthesis), then the TO token `$C1` and the STEP token `$C0`: consistent with `FOR var = expr TO expr [STEP expr]`. The array-element case after the variable (`$D6`) is still unexplained.
- **NEXT** ($2F00): accepts the numeric-variable token `$D1` **or `$D2`**. `$D2` is not a variable marker: the tokeniser writes `$D2` (or `$D3`) followed by 4 bytes for a decimal constant (see the tokeniser section of `COMX_BASIC_V1.00_dispatch_and_video.md`, "Numeric constants"). Why NEXT accepts it is not explained. The idea that `$D2` marks references after RUN+ is not supported: the ROM writes it at typing time.
- **GOSUB** ($2F3C) and **GOTO** ($312A): both compare a value with `$B4` first; it is not a keyword reference in this context (probably a stack-frame marker); the expression is read with SEP R4 calls. No further form detail found.
- Not yet read: where error 7 (mixed modes) is raised, the details of the stack frame of FOR/GOSUB.

## ROM check: error 7 (MIXED MODE) (read 2026-12-04, INFERRED)
The only place that raises error 7 is `$1BC0` (`CALL $1076` + 7). It is reached after `GHI R8; ANI $0C; XRI $0C; BNZ $1BC4` (`$1BB9-$1BBE`): the error comes when bits 2 and 3 of R8.1 are both set. `FOR` also masks the same bits (`ANI $0C` at `$2350`). The bits are probably the mode flags of the two operands (integer / floating point), so "both set" means a mixed-mode operation; which bit is which is not established. The routine is entered after a call to the RAM hook `$42A3`. Where the flags are set from the operands has not been traced.

## Observation in the emulator: IF ... THEN GOTO (2026-12-04, from the user, Emma) - WITHDRAWN, see the next section
In the CTONE test program (`COMX_CTONE_test.bas`) the lines `IF N=10 THEN GOTO 170`, `IF N>127 AND N<144 THEN GOTO 170` and `IF KEY=0 THEN GOTO 210` gave **error 42** (unacceptable line end or non-executable statement). With `THEN` removed (`IF N=10 GOTO 170`) the program runs. The manual's own examples use `THEN GOTO`, so the cause is unknown (the lines were typed through a keyfile; not retested in isolation). The ROM raises error 42 only at `$16E7` and `$1C9A`; `KEY` cannot raise it. To retest: a single `IF A=1 THEN GOTO 100` typed by hand.

## Observation in the emulator: AND binds tighter than the relational operators (2026-12-04, from the user, Emma)
`IF N>127 AND N<144 GOTO 170` ran for N below 128 and raised **error 42** at N=128. Reading: AND (priority of + and -, manual 5.3) is evaluated before `>` and `<`, so the line means `N > (127 AND N) < 144`; with N >= 128 the first comparison is true, the IF handler then finds a second `<` where a statement should start (error 42, "unacceptable line end"). For N < 128 the comparison is false and the rest of the line is never parsed. So `IF ... THEN GOTO` was not the cause (the earlier guess in the previous section is withdrawn). Rule for programs: one comparison per IF, or parentheses around each comparison (not tested).

## Observations from the Emma tests of 2026-12-04 (cursor codes, FOR frames)

- Cursor codes 128-134 (COMX_cursor_codes_test.bas): 128 up, 129 RIGHT, 130 down, 131 LEFT, 132 start of row, 133 clear to end of screen (COMX_clear_test.bas: row 11 from the cursor and rows 12-13 blanked, cursor unchanged), 134 left. The manual swaps 129/131.
- FOR/NEXT (COMX_for_array_test.bas, test2): the same variable in nested loops works (`56/`); `NEXT J` after leaving an inner `FOR I` with GOTO gives error 26; re-executing `FOR K` without NEXT accumulates frames and stops with error 11 after 1536 executions (N=1536). The size of a frame follows from COMX_stack_test.bas (MEM before and after 10 frames).
- Note: CLS clears from the cursor to the end of the screen, not the whole screen (the listing typed by a keyfile stays above the output).
