---
owner: chat "Organizzazione del database"
scope: formulaic parameter names and descriptions for statements and functions that mean the same in every dialect (rule of 2026-12-13); the names the system chats use in their generators
status: stable
last_review: 2026-12-13
cap: 15 KB
---

# Formulaic parameter names

A parameter name is descriptive, without spaces (`_`); a single letter is accepted when it is descriptive (`x`, `y`). For the statements below the meaning is the same in every dialect, so the names and the descriptions are fixed. The name carries the meaning, not the position: the order in the syntax follows the manual of the dialect. Allowed values, origin (0 or 1), units and tables go in the limit of the parameter, not in the name. A name of the manual that differs stays in `original_syntax`. Where the meaning changes between dialects the name is free and the description specific. Statements of one system only (COMX DOS, USB, CARD...) stay with the chat of the system, with the same rule of descriptive names.

## Program flow

| Statement | Names (description) |
|---|---|
| FOR...TO...STEP | `var` (Loop control variable.), `start` (Initial value.), `limit` (Final value.), `incr` (Increment; defaults to 1 if STEP is omitted.) |
| FOR...TO | `var`, `start`, `limit` as above |
| NEXT | `var` (Loop control variable.) |
| IF...THEN, IF...GOTO | `condition` (Expression tested.), `line` (Line to jump to when the condition is true.) or `statement` (Statement run when the condition is true.) |
| ELSE | `line` or `statement` (... when the condition is false.) |
| WHILE, UNTIL | `condition` (Expression tested.) |
| GOTO, GOSUB, RUN, RESTORE, ON ERROR GOTO, RESUME | `line` (Target line number.) |
| LIST, DELETE, RENUMBER | `first` (First line of the range.), `last` (Last line of the range.) |
| ON...GOTO, ON...GOSUB | `index` (Expression that selects the line.), `line_list` (List of target line numbers.) |
| DEF FN | `name` (Name of the function.), `argument` (Dummy argument.), `expression` (Definition.) |
| FN call | `argument` (Value passed to the function.) |
| DEF PROC, procedure call | `name` (Name of the procedure.), `parameter` (Value passed to the procedure; repeatable.) |
| REM | `text` (Comment ignored by the interpreter.) |
| RANDOMIZE, RAND | `seed` (Value that starts the random sequence.) |
| ERROR | `number` (Error code to raise.) |

A computed jump (an expression in place of a constant line) keeps the name: the limit of the parameter says it.

## Variables, arrays, memory

| Statement | Names (description) |
|---|---|
| LET, `=` | `variable` (Variable that receives the value.), `expression` (Value assigned.) |
| READ | `variable` (Variable that receives the next DATA value.) |
| DATA | `value` (Constant stored for READ.) |
| DIM, REDIM, ERASE | `array` (Name of the array.), `size` (Highest subscript of the dimension.; with several dimensions `size_1`, `size_2`, ... or one repeatable `size`) |
| String of fixed length (DIM A$(20)) | `length` (Maximum length of the string.) |
| POKE | `address` (Memory address.), `value` (Byte to store.) |
| PEEK | `address` (Memory address read.) |
| BSAVE, BLOAD, MOVE, FILL | `start` (First address of the block.), `end` (Last address of the block.) or `length` (Length of the block in bytes.), `destination` (Address the block is copied to.) |
| HIMEM, LOMEM | `address` (Memory address.) |
| CLEAR with string space | `size` (Bytes reserved for strings.) |
| CALL, USR, EXEC, SYS | `address` (Address of the machine-code routine.), `argument` (Value passed to the routine.); the returned value goes in the notes |

## Input and output

| Statement | Names (description) |
|---|---|
| INPUT | `prompt` (Text shown before the question mark.), `variable` (Variable that receives the typed value; repeatable.) |
| GET | `variable` (Variable that receives the character.) |
| PRINT | `item` (Value or text to print; repeatable.) Labels, formulas and strings of the manual are all `item`; the syntax line is `PRINT item[,item]...` |
| PRINT USING, FORMAT | `format` (Format string that describes the layout of the values.), `item` |
| TAB | `column` (Column to move to.) |
| SPC | `count` (Number of spaces to print.) |
| AT, LOCATE, PRINT AT, HTAB, VTAB | `row`, `column` (Row / Column of the text cursor position.); `position` (Screen position as a single number.) where the dialect has one number |
| Pixel coordinates (PLOT, DRAW, CIRCLE...) | `x` (Horizontal coordinate.), `y` (Vertical coordinate.), `radius` (Radius of the circle.) |
| Relative graphic cursor | `dx` (Horizontal offset from the current position.), `dy` (Vertical offset from the current position.); polar: `angle`, `length` |
| File names (OPEN, LOAD, SAVE, MERGE, CHAIN, KILL) | `filename` (Name of the file or program.); rename: `old_name`, `new_name` |
| Logical file number (OPEN, CLOSE, PRINT#, INPUT#, GET#, PUT#, EOF, LOF) | `channel` (Logical file number given in OPEN.); the `#` belongs to the syntax of the keyword |
| Devices (number, "A:", "LPT:", "CAS:") | `device` (Device the operation uses.); `secondary` (Secondary address or command channel of the device.) |

## Functions

| Group | Names (description) |
|---|---|
| Direct trigonometric functions (SIN, COS, TAN, COT...) | `angle`: "Angle, in radians." If the unit can be changed by the program: "Angle, in current angle unit."; if the dialect has specialised statements for other units: "Angle, in degrees/grads." as the dialect says |
| All other numeric functions (ABS, SGN, INT, SQR, EXP, LOG, LN, ASN, ACS, ATN, RND...) | `expr` (Numeric expression the function is applied to.) |
| Two-number functions (MAX, MIN, MOD, ATN2) | `expr_1`, `expr_2`; ATN2 `y`, `x`; `left`, `right` where it is an operator |
| LEN, VAL, ASC | `string` (String to examine.) |
| CHR$ | `code` (Character code.) |
| STR$ | `number` (Number to convert.) |
| LEFT$, RIGHT$, MID$ | `string`, `count` (Number of characters.), `start` (Position of the first character, counted from 1.), `length` |
| INSTR | `string`, `search` (String to look for.), `start` (Position the search begins at.) |
| STRING$, SPACE$ | `count`, `character` |
| Operators | `left` (Left operand.), `right` (Right operand.), `operand` (Operand of a unary operator.) |
| Unused argument of a function (the dialect requires it, the function ignores it: RND(0) of some dialects, FRE(0), POS(0)) | `dummy` (Not used, the function ignores it.) |
| CHANGE (string <-> character codes) | `string` (String converted.), `array` (Array that holds or receives the character codes.) |
| Substring `A$(m,n)` (Apple I...) | `start` (Position of the first character, counted from 1.), `end` (Position of the last character.) |
| Parentheses `( )` | `expr` (Expression evaluated first.) |

## Colour, sound, time

| Statement | Names (description) |
|---|---|
| Colour | `color` (Color code from the color table of the machine.); two colours `ink`, `paper`; Sinclair also `bright`, `flash` |
| BEEP, SOUND | `pitch`, `duration`, `volume`, `channel` (here the sound channel, not the file number: the description says so) |
| PAUSE, WAIT, SLEEP | `time` (Duration, in the unit given by the dialect.); the unit goes in the limit |
| TI, TIME$, DATE$ | no parameters: reserved variables |

## Second pass (not fixed yet)

Screen (SCREEN, MODE, WINDOW, redefined characters) and error variables (ERR, ERL) wait until the chats have adapted the first part.
