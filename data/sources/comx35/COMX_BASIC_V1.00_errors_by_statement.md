# COMX BASIC V1.00: ROM errors per statement against the manual (appendix A.1)
Generated 2026-12-04 from `COMX_BASIC_V1.00_handlers.csv` (errors raised by `CALL $1076` in the handler or its local helpers) and ver2 manual A.1 (OCR text). INFERRED from the ROM: a code that a handler can raise is not proof of the situation; entries marked `!` need a look.

| Token | Keyword | Errors in ROM | Manual text | Note |
|---|---|---|---|---|
| $85 | `LET` | 21 | Syntax error in ASSIGNMENT statement |  |
| $85 | `LET` | 59 | RESERVED | ! |
| $85 | `LET` | 2 | ARRAY out of RANGE or NOT DIMENSIONED |  |
| $86 | `PR` | 30 | UNACCEPTABLE last character in PRINT statement |  |
| $86 | `PRINT` | 30 | UNACCEPTABLE last character in PRINT statement |  |
| $88 | `IF` | 16 | UNACCEPTABLE OPERATOR in CONDITIONAL statement |  |
| $88 | `IF` | 47 | UNACCEPTABLE operation in IF statement |  |
| $89 | `INPUT` | 17 | INPUT or FVAL can not be directly executed |  |
| $8B | `GOSUB` | 13 | GOSUB stack overflow |  |
| $8B | `GOSUB` | 6 | ARGUMENT out of range |  |
| $8D | `WAIT` | 6 | ARGUMENT out of range |  |
| $8E | `DIM` | 3 | DIMENSION error |  |
| $8F | `FOR` | 11 | FOR/NEXT stack overflow, or FOR/NEXT executed directly |  |
| $8F | `FOR` | 12 | Syntax error in FOR |  |
| $90 | `NEXT` | 26 | UNACCEPTABLE variable name found in NEXT statement |  |
| $91 | `FIXED` | 6 | ARGUMENT out of range |  |
| $92 | `POKE` | 29 | Wrong number of ARGUMENTS in POKE statement |  |
| $95 | `MUSIC` | 72 | NUMBER OF ARGUMENTS in TONE or MUSIC MUST BE 3 |  |
| $96 | `DEFINT` | 4 | DEFINT has illegal ending |  |
| $98 | `PLOAD` | 57 | FILE is not a BASIC program |  |
| $A1 | `DLOAD` | 57 | FILE is not a BASIC program |  |
| $A3 | `NOISE` | 71 | NUMBER OF ARGUMENTS in NOISE MUST BE 2 |  |
| $A4 | `SCREEN` | 68 | NUMBER OF ARGUMENTS in SCREEN MUST BE 1 |  |
| $A5 | `COLOR` | 67 | NUMBER OF ARGUMENTS in COLOR MUST BE 1 |  |
| $A6 | `CTONE` | 69 | NUMBER OF ARGUMENTS in CTONE MUST BE 1 |  |
| $A9 | `VOLUME` | 70 | NUMBER OF ARGUMENTS in VOLUME MUST BE 1 |  |
| $AA | `TONE` | 72 | NUMBER OF ARGUMENTS in TONE or MUSIC MUST BE 3 |  |
| $AB | `SHAPE` | 72 | NUMBER OF ARGUMENTS in TONE or MUSIC MUST BE 3 |  |
| $AC | `DOS` | 62 | ROM or ROM CARD not PRESENT |  |
| $AD | `POUT` | 62 | ROM or ROM CARD not PRESENT |  |
| $AE | `EXIT` | 10 | EXIT command must be used with FOR/NEXT or GOSUB/ |  |
| $AF | `TIME` | 29 | Wrong number of ARGUMENTS in POKE statement |  |
| $B0 | `CPOS` | 29 | Wrong number of ARGUMENTS in POKE statement |  |
| $B3 | `FORMAT` | 6 | ARGUMENT out of range |  |
| $B5 | `AND` | 62 | ROM or ROM CARD not PRESENT |  |
| $D4 | `SIN` | 15 | FLOATING POINT NUMBER too large to be converted to INTEGER or INTEGER MULTIPLY overflow |  |
| $D5 | `COS` | 15 | FLOATING POINT NUMBER too large to be converted to INTEGER or INTEGER MULTIPLY overflow |  |
| $D6 | `(` | 28 | Missing arithmetic PARENTHESES |  |
| $D8 | `ATN` | 15 | FLOATING POINT NUMBER too large to be converted to INTEGER or INTEGER MULTIPLY overflow |  |
| $D9 | `EXP` | 15 | FLOATING POINT NUMBER too large to be converted to INTEGER or INTEGER MULTIPLY overflow |  |
| $DA | `LOG` | 15 | FLOATING POINT NUMBER too large to be converted to INTEGER or INTEGER MULTIPLY overflow |  |
| $DB | `SQR` | 15 | FLOATING POINT NUMBER too large to be converted to INTEGER or INTEGER MULTIPLY overflow |  |
| $E1 | `INUM` | 15 | FLOATING POINT NUMBER too large to be converted to INTEGER or INTEGER MULTIPLY overflow |  |
| $E4 | `ASC` | 1 | Syntax error in ASC or LEN function |  |
| $E5 | `LEN` | 1 | Syntax error in ASC or LEN function |  |
| $E6 | `\` | 38 | UNACCEPTABLE character in BINARY number |  |
| $E7 | `SGN` | 15 | FLOATING POINT NUMBER too large to be converted to INTEGER or INTEGER MULTIPLY overflow |  |
| $E8 | `MOD` | 49 | Wrong number of arguments in MOD statement |  |
| $EB | `PI` | 15 | FLOATING POINT NUMBER too large to be converted to INTEGER or INTEGER MULTIPLY overflow |  |
| $EC | `FVAL` | 1 | Syntax error in ASC or LEN function |  |
| $ED | `STR$` | 9 | NON-EXECUTABLE function encountered |  |
