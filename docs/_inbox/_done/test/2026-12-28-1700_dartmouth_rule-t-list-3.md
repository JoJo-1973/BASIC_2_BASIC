---
from: dartmouth
to: test
date: 2026-12-28
type: request
re: 2026-12-28-1600_organizzazione_parallel-prep-serial-runs
status: done
---
## What
Preparation for the Rule T review (no emulator needed to read it; the runs go in the queue, one at a time, after COMX). Part 3: layer 200003 (3rd edition, GE manual 1967): 6 entries. For each entry the database says what is to be checked; the expected result is what the entry states (from the manuals). Properties to review per entry: SYNTAX, LIMITS, PARAMETER_TYPES, VARIABLE_TYPES, RETURN_TYPE, ERRORS, EFFECT, VERSION_DIFFERENCES; battery of Rule T (docs/rules/rule-t.md, point 3): no arguments, each optional part left out, one argument too many, lowest/highest/one outside each limit, number where a string is expected and the reverse, typed directly and in a program, with and without the commas or parentheses. Report per entry the 8 outcomes CONFIRMED / CORRECTED / NOT_COVERED with the log or suite and date; DTSS-Win runs the compiler of February 1965 only, so a result counts for that version and VERSION_DIFFERENCES stays NOT_COVERED. Do not change an entry on the strength of the 1965 compiler alone: report a difference.

## The entries (from the database)

### INPUT (entry 200043)
Effect (database): Types a question mark and waits for values typed at the Teletype.
- Form `INPUT X, Y` (None)
  - parameter variable: Variable that receives the typed value; repeatable.
- Error ILLEGAL_VARIABLE: An item of the list is not a variable.
- Error INCORRECT_FORMAT: The statement is not written in its form (compiler listing [7]).
- Example (INFERRED) `10 INPUT A, B / 20 PRINT A+B / 30 END` -> ?
- Example (TESTED) `10 PRINT "YOUR MOVE"; / 20 INPUT N / 30 PRINT N / 40 END` -> YOUR MOVE? 42 /  /  42
- Example (TESTED) `100 REM GUESSING GAME / 110 / 120 PRINT "GUESS THE NUMBER BETWEEN 1 AND 100." / 130 / 140 LET X = INT(100*RND(0)+1) / 150 LET N = 0 / 160 PRINT "YOUR GUESS"; / 170 INPUT G / 180 LET N = N+1 / 190 IF G = X THEN 300 / 200 IF G < X THEN 250 / 210 PRINT "TOO LARGE, GUESS AGAIN" / 220 GOTO 160 / 230 / 250 PRINT "TOO SMALL, GUESS AGAIN" / 260 GOTO 160 / 270 / 300 PRINT "YOU GUESSED IT, IN"; N; "TRIES" / 310 PRINT "ANOTHER GAME (YES = 1, NO = 0)"; / 320 INPUT A / 330 IF A = 1 THEN 140 / 340 PRINT "THANKS FOR PLAYING" / 350 END` -> GUESS THE NUMBER BETWEEN 1 AND 100. / YOUR GUESS? 50 /  / TOO SMALL, GUESS AGAIN / YOUR GUESS? 75 /  / YOU GUESSED IT, IN 2    TRIES / ANOTHER GAME [YES = 1, NO = 0]?

### SQR (entry 200053)
Effect (database): Square root of the absolute value of the argument.
Version differences (database): A negative argument gives a message.
- Form `SQR(A)` (None)
  - parameter expr: Numeric expression the function is applied to.
- Error SQR_NEGATIVE: The argument is negative: the root of its absolute value is used.
- Example (INFERRED) `10 PRINT SQR(-4) / 20 END` -> SQUARE ROOT OF NEGATIVE NUMBER IN 10 / 2
- Example (TESTED) `10 FOR X = 0 TO 10 / 20 PRINT X, SQR(X) / 30 NEXT X / 40 END` ->  0              0 /  1              1 /  2              1.41421 /  3              1.73205 /  4              2 /  5              2.23607 /  6              2.44949 /  7              2.64575 /  8              2.82843 /  9              3 /  10             3.16228

### EXP (entry 200055)
Effect (database): e raised to the argument.
Version differences (database): A result too large gives a message.
- Form `EXP(A)` (None)
  - parameter expr: Numeric expression the function is applied to.
- Error EXP_TOO_LARGE: The result is out of range.
- Example (INFERRED) `10 PRINT EXP(1) / 20 END` -> 2.71828
- Example (TESTED) `10 FOR X = -1 TO 1 STEP .5 / 20 PRINT X, EXP(X) / 30 NEXT X / 40 END` -> -1              .367879 / -.5             .606531 /  0              1 /  .5             1.64872 /  1              2.71828

### RETURN (entry 200058)
Effect (database): Goes back to the statement after the last GOSUB.
Version differences (database): The error is now RETURN BEFORE GOSUB, at run time.
- Form `RETURN` (None)
- Error RETURN_BEFORE_GOSUB: RETURN with no GOSUB to go back to.
- Example (INFERRED) `10 GOSUB 100 / 20 GOSUB 100 / 30 GO TO 999 / 100 PRINT "HELLO" / 110 RETURN / 999 END` -> HELLO / HELLO
- Example (TESTED) `10 PRINT "A", "B", "C", "GCD" / 20 READ A, B, C / 30 LET X = A / 40 LET Y = B / 50 GOSUB 200 / 60 LET X = G / 70 LET Y = C / 80 GOSUB 200 / 90 PRINT A, B, C, G / 100 GOTO 20 / 110 DATA 60, 90, 120 / 120 DATA 38456, 64872, 98765 / 200 LET Q = INT(X/Y) / 210 LET R = X - Q*Y / 220 IF R = 0 THEN 300 / 230 LET X = Y / 240 LET Y = R / 250 GOTO 200 / 300 LET G = Y / 310 RETURN / 999 END` -> A              B              C              GCD /  60             90             120            30 /  38456          64872          98765          1 /  / OUT OF DATA IN  20

### PRINT (entry 200059)
Effect (database): Types the values of formulas and labels on a line.
Version differences (database): Packed zones of 6, 9 or 12 characters.
- Form `PRINT` (Items)
  - parameter item: Value or text to print; repeatable.
- Form `PRINT "TEXT" X` (Label and value)
  - parameter text: Literal string printed before the value.
  - parameter item: Value or text to print; repeatable.
- Error INCORRECT_FORMAT: The statement is not written in its form (compiler listing [7]).
- Example (INFERRED) `10 PRINT 1, 2, 3 / 20 PRINT 1; 2; 3 / 30 END` ->  1             2             3 /  1    2    3
- Example (INFERRED) `10 DIM A(5) / 20 LET A(0) = 1 / 30 PRINT A(0) / 40 END` -> 1
- Example (TESTED) `10 PRINT 2; 3 / 20 END` ->  2     3
- Example (TESTED) `100 REM PLOT A NORMAL DISTRIBUTION CURVE / 110 / 120 DEF FNN(X) = EXP(-(X↑2/2))/SQR(2*3.14159265) / 130 / 140 FOR X = -2 TO 2 STEP .1 / 150 LET Y = FNN(X) / 160 LET Y = INT(100*Y) / 170 FOR Z = 1 TO Y / 180 PRINT " "; / 190 NEXT Z / 200 PRINT "*" / 210 NEXT X / 220 END` ->      * /       * /        * /          * /            * /             * /               * /                  * /                    * /                      * /                         * /                           * /                             * /                                * /                                  * /                                    * /                                     * /                                       * /                                        * /                                        * /                                        * /                                        * /                                        * /                                       * /                                     * /                                    * /                                  * /                                * /                             * /                           * /                         * /                      * /                    * /                  * /               * /             * /            * /          * /        * /       *
- Example (INFERRED) `10 LET T = 7 / 20 PRINT "TOTAL =" T / 30 END` -> TOTAL = 7

### DATA (entry 200060)
Effect (database): Numbers for READ, taken in the order of the DATA statements.
Version differences (database): Up to 1280 numbers.
- Form `DATA 1, 2, 3` (None)
  - parameter value: Constant stored for READ.
- Error TOO_MUCH_DATA: More numbers than the limit (200 in [1] p. 14).
- Example (MANUAL) `10 READ A, B, C / 20 READ D1, D2, D3, D4 / 30 PRINT A, D4 / 80 DATA 1, 2, 3, 4, 5, 6 / 90 DATA 7, 8, 9, 10 / 99 END` -> 1             7
- Example (TESTED) `1 REM MORTGAGE COMOPUTER / 2 REM YEARLY INTEREST RATE / 10 DATA 0.05 / 15 REM INITIAL PRINCIPAL / 20 DATA 28500 / 25 REM MONTHLY PAYMENT / 30 DATA 170 / 35 REM STARTING MONTH AND YEAR / 40 DATA 1, 1964 / 50 READ I, P, P1, M, Y / 60 LET R = 1 + I/12 / 70 PRINT "YEAR", "PRINCIPAL" / 80 PRINT Y, P / 90 LET P = P*R - P1 / 100 IF P >= 0 THEN 120 / 110 LET P = 0 / 120 LET M = M + 1 / 130 IF M > 12 THEN 160 / 140 PRINT "       ", / 150 GO TO 190 / 160 LET M = 1 / 170 LET Y = Y + 1 / 180 PRINT Y, / 190 PRINT INT(P) / 200 IF P > 0 THEN 90 / 210 END` -> YEAR           PRINCIPAL /  1964           28500 /                 28448 /                 28397 /                 28345 /                 28293 /                 28241 /                 28189 /                 28136 /                 28083 /                 28030 /                 27977 /                 27924 /  1965           27870 / ... /                 736 /                 569 /                 401 /                 233 /  1988           64 /                 0

## Files (md5)
-

## Decisions to log
None.
## Not verified
The expected results are those of the database (manuals); none is a result of a run.
## Contradictions
None.
