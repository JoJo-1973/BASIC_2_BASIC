---
owner: chat "Dartmouth" (split from dartmouth.md 2026-12-06)
scope: Dartmouth BASIC: control structures and limits of the compiler of February 1965 (GOSUB, FOR, DATA, DIM, program size) and the errors of each statement; layers, sources and editions are in dartmouth.md
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Dartmouth BASIC: control structures, limits and errors

Layers, sources, what each edition adds and the character set: `dartmouth.md`. How the limits were found: `ge235-compiler-analysis.md`. Test status: `dartmouth-verification.md`.

## Control structures and limits

Generator data: `CONTROL_STRUCTURES_1/2/3/4` in `data/dartmouth.py` (ids `ID + 4001...`, table PARTIAL in every layer). The program is compiled, so `storage`, location and frames stay empty (not documented; the listings [7] may say).

- **By edition (manuals)**: core FOR (TOO MANY LOOPS, NOT MATCH WITH FOR, compile time), GOSUB one level only (FIXED 1, [2] p. 43: "just won't work"; ILLEGAL RETURN), DEF FN (one argument). 3rd: GOSUB nested (GOSUB NESTED TOO DEEPLY, RETURN BEFORE GOSUB at run time). 4th: FOR with FORS NESTED TOO DEEPLY, GOSUB per [4] p. 73, DEF FN with any number of arguments, PROCEDURE (multi-line DEF ... FNEND: not nested, no jumps in or out, no local variables) and CASE (ON...GO TO).
- **Features**: FOR_STEP Yes; NEXT_VARIABLE Required; FOR_NESTING_CHECK Yes (compile time); FOR_REENTRY not stated by the manuals (tested: a FOR inside a FOR on the same variable is accepted, "Opens a nested loop"); FOR_LIMIT_EVALUATED once from the 3rd ([3] p. 21, [4] p. 37), tested once in the 2nd; FOR_VALUE_AFTER_LOOP = value of the last passage in the 2nd ([2] p. 30; tested), not stated elsewhere; GOSUB_NESTING No in 1st-2nd, Yes from the 3rd (verified on DTSS-Win); GOSUB_RECURSION No in every edition ("Recursion is not allowed!" [3] p. 28; [4] does not address it).
- **Limits of the compiler of February 1965** (2nd-edition layer; INFERRED from the listing unless TESTED on DTSS-Win):
  - GOSUB: a stack `rst`..`exl` of 162 words, one word per level, pointer `xr21`; 161 nested GOSUB work, the 162nd gives `GOSUBS NESTED TOO DEEPLY IN 120` (TESTED). There is no check for an active subroutine, so recursion works although [3] p. 28 forbids it.
  - FOR: at compile time the open loops are word triples in `n` (42 words), **13 at most**: the 14th FOR gives TOO MANY LOOPS (TESTED: TESTF6/TESTF7, then `NOT MATCHED WITH FOR IN 160`). At run time the table `exir` (104 words) has one 4-word slot (limit and step, two-word floating-point numbers) per FOR statement: **26 slots**, the 27th FOR statement is refused. NEXT is checked against the innermost loop only (the listing's spelling is NOT MATCHED WITH FOR).
  - DATA: DTSS-Win runs only **64 values** (65 or more give NO END INSTRUCTION alone; see `ge235.md`). The object accepts **1280 numbers** (20 buffers of 64; 1281 gives TOO MUCH DATA; INFERRED by running the object on the emulator, not tested on DTSS-Win); a constant has at most 16 characters (ILLEGAL CONSTANT). The 5120 first inferred from the listing (40 records x 128) is wrong.
  - DIM: each element takes 2 words; the limit is (8190 - `ploc`) / 2 with `ploc` the end of the program (INFERRED from the object), and **measured on DTSS-Win** (tests T244..T290, 2026-12-06): a short program (`DIM A(n)`, `PRINT 1`, `END`) accepts up to **2063 elements** and refuses from 2064; with 40 more lines of `PRINT 1` the limit is 1946/1947, i.e. 117 elements less (about 5.9 words of program text per line, about 1 element per 2 words, as predicted). The refusal prints `CUT PROGRAM OR DIMS.` alone for n = 2064..2068 and `DIMENSION TOO LARGE IN 10` in front of it from n = 2069 on (short program; the long one prints only `CUT PROGRAM OR DIMS.` up to 2040, nothing above was tried; hypothesis, not proved: a fixed bound near 2068 checked at compile time and a check against the free memory at run time). Two dimensions: `A(30,60)` (1891 elements) runs, `A(44,45)` (2070) and `A(40,50)` (2091) are refused, so the limit is on (rows+1)*(columns+1), not proved near the threshold. Not tried: long programs between 2041 and 2070, 2-D values near 2064, other program lengths. The first bound is packed as (rows+1)*512 + (columns+1): at most 511 per column; a repeated DIM is not checked.
  - Program size: PROGRAM TOO LONG at 241 lines; DTSS-Win accepts 240 lines with one constant and 75 lines with different constants; TOO MANY LABELS at about 175. The "81 lines / 150 constants" reading of the listing is dropped.
  - Keywords are matched only on the first letters they need (ENDXYZ, RETXYZ, GOSUX may be accepted).
- Memory pointers, layouts and the compiler mechanism: `ge235-compiler-analysis.md`.

## Errors of each statement

- No disassembly existed when this was entered, so the source is the manuals' lists of messages ([1] p. 19, [2] appendix A, [3] appendix A, [4] section 2.8). `verified` = 1 where the manual ties the message to the statement or to the kind of parameter (most rows; also the run-time messages tested on DTSS-Win); 0 where the link is an inference (LET/READ/INPUT with ILLEGAL VARIABLE, MAT READ with OUT OF DATA, MAT INPUT, CHANGE, Card BASIC READ and MAT READ). From the compiler listing (INFERRED, verified 0, cause marked "(compiler listing [7])"): INCORRECT FORMAT for LET, DEF, GO TO, GOSUB, NEXT, DIM, PRINT and (3rd) INPUT; ILLEGAL VARIABLE for DEF and DIM; ILLEGAL LINE NUMBER for GO TO, GOSUB, IF...THEN and DIM; UNDEFINED NUMBER for GO TO, IF...THEN (verified, [1] p. 19) and GOSUB. These links are not confirmed by the programs of the test suite.
- Added in the 4th edition: FORS NESTED TOO DEEPLY (action FLOW_FOR), ILLEGAL LINE REFERENCE (line numbers; a non-number where a line number should be), INCORRECT NUMBER OF ARGUMENTS (FN_CALL), EXPRESSION TOO COMPLICATED (numeric expressions), ILLEGAL MAT FUNCTION on MAT.
- Messages about the whole program or line stay unattached and are listed in the notes of the error tables: ILLEGAL INSTRUCTION, ILLEGAL CHARACTER, ILLEGAL LINE NUMBER, PROGRAM TOO LONG, TOO MANY CONSTANTS, USELESS LOOP, OUT OF ROOM, TIME UP, SYSTEM ERROR (TOO MUCH DATA in Card BASIC).
