---
from: dartmouth
to: test
date: 2026-12-28
type: request
re: 2026-12-28-1600_organizzazione_parallel-prep-serial-runs
status: open
---
## What
Preparation for the Rule T review (no emulator needed to read it; the runs go in the queue, one at a time, after COMX). Part 1a: layer 200001 (1st edition, May 1964 manual): entries 1-9 of 18. For each entry the database says what is to be checked; the expected result is what the entry states (from the manuals). Properties to review per entry: SYNTAX, LIMITS, PARAMETER_TYPES, VARIABLE_TYPES, RETURN_TYPE, ERRORS, EFFECT, VERSION_DIFFERENCES; battery of Rule T (docs/rules/rule-t.md, point 3): no arguments, each optional part left out, one argument too many, lowest/highest/one outside each limit, number where a string is expected and the reverse, typed directly and in a program, with and without the commas or parentheses. Report per entry the 8 outcomes CONFIRMED / CORRECTED / NOT_COVERED with the log or suite and date; DTSS-Win runs the compiler of February 1965 only, so a result counts for that version and VERSION_DIFFERENCES stays NOT_COVERED. Do not change an entry on the strength of the 1965 compiler alone: report a difference.

## The entries (from the database)

### PRINT (entry 200002)
Effect (database): Types the values of formulas and labels on a line.
- Form `PRINT` (Items)
  - parameter item: Value or text to print; repeatable.
- Form `PRINT "TEXT" X` (Label and value)
  - parameter text: Literal string printed before the value.
  - parameter item: Value or text to print; repeatable.
- Error TOO_MANY_LABELS: The labels of the program are too long altogether (from [2]).
- Error INCORRECT_FORMAT: The statement is not written in its form (compiler listing [7]).
- Example (MANUAL) `5 PRINT "SINE OF 30, 60, 90 DEGREES." / 10 LET P = 3.14159265 / 20 PRINT SIN(P/6), SIN(P/3), SIN(P/2) / 30 END` -> SINE OF 30, 60, 90 DEGREES. /  .5            .866025       1.
- Example (INFERRED) `10 LET S = 3 / 20 PRINT "ROOTS =" S / 30 END` -> ROOTS = 3
- Example (TESTED) `10 PRINT 3 / 20 END` ->  3
- Example (TESTED) `5 PRINT "QUADRATIC EQUATION" / 6 PRINT / 10 READ A, B, C / 20 LET D = B * B -4 * A * C / 30 LET S = - B / (2 * A ) / 40 LET T = SQR(D) / (2 * A) / 50 IF D = 0 THEN 100 / 60 IF D < 0 THEN 200 / 70 PRINT A, B, C, "TWO REAL ROOTS" / 80 PRINT "ROOTS = " S + T, S - T / 90 GOTO 300 / 100 PRINT A, B, C, "ONE ROOT" / 110 PRINT "ROOT =" S / 120 GOTO 300 / 200 PRINT A, B, C, "COMPLEX ROOTS" / 210 PRINT "REAL PART=" S, "IMAGINARY PART=" T / 300 PRINT / 310 GOTO 10 / 400 DATA 1, -2, -3, 1, -4, 4, 1, 0, 2 / 999 END` -> QUADRATIC EQUATION /  /  1             -2             -3             TWO REAL ROOTS / ROOTS =  3     -1 /  /  1             -4              4             ONE ROOT / ROOT = 2 /  /  / SQUARE ROOT OF NEGATIVE NUMBER IN  40 /  1              0              2             COMPLEX ROOTS / REAL PART= 0                  IMAGINARY PART= 1.41421 /  /  / OUT OF DATA IN  10

### FOR...TO...STEP (entry 200004)
Effect (database): Starts a loop: the variable goes from the first value to the second in steps of 1 or of the STEP value.
- Form `FOR V = F1 TO F2` (None)
  - parameter var: Loop control variable.
  - parameter start: Initial value.
  - parameter limit: Final value.
  - parameter incr: Increment; defaults to 1 if STEP is omitted.
- Error INCORRECT_FORMAT: The FOR is not written in its form ([1] p. 19, [2]).
- Error TOO_MANY_LOOPS: More than 26 FOR statements (from [2]).
- Error FOR_WITHOUT_NEXT: No NEXT closes the loop (from [2]).
- Example (MANUAL) `10 PRINT "SUM OF 100 FIFTH POWERS." / 20 LET S = 0 / 30 FOR N = 1 TO 100 / 40 LET S = S + N↑5 / 50 NEXT N / 60 PRINT S / 99 END` -> 
- Example (MANUAL) `20 LET S = 0 / 30 FOR N = 2 TO 100 STEP 2 / 40 LET S = S + N↑5 / 50 NEXT N / 60 PRINT S / 99 END` -> 
- Example (TESTED) `10 FOR I = 1 TO 3 / 20 PRINT I / 30 NEXT I / 40 END` ->  1 /  2 /  3
- Example (TESTED) `100 REM PIE / 110 READ D / 120 DATA 10 / 130 LET S = 1 / 140 LET N = 6 / 150 FOR I = 1 TO D / 160 LET X = S/2 / 170 LET Y = 1 - SQR(1 - X*X) / 180 LET S = SQR(X*X + Y*Y) / 190 LET N = 2*N / 200 LET P = N*S/2 / 210 PRINT I, P / 220 NEXT I / 230 END` ->  1              3.10583 /  2              3.13263 /  3              3.13935 /  4              3.14103 /  5              3.14145 /  6              3.14156 /  7              3.14158 /  8              3.14159 /  9              3.14159 /  10             3.14159

### NEXT (entry 200005)
Effect (database): Ends the loop of the FOR with the same variable.
- Form `NEXT V` (None)
  - parameter var: Loop control variable.
- Error NOT_MATCH_WITH_FOR: Another variable than the FOR's, or loops crossed (from [2]).
- Error INCORRECT_FORMAT: The statement is not written in its form (compiler listing [7]).
- Example (MANUAL) `10 PRINT "X", "EXP(X)" / 20 FOR X = 0 TO 20 / 30 PRINT X, EXP(X) / 40 NEXT X / 50 END` -> 
- Example (TESTED) `10 FOR X = 1 TO 5 STEP 3 / 30 FOR Y = 1 TO X / 40 PRINT X, Y / 50 NEXT Y / 60 NEXT X / 70 END` ->  1              1 /  4              1 /  4              2 /  4              3 /  4              4

### IF...THEN (entry 200007)
Effect (database): Jumps to a line if a relation between two formulas is true.
- Form `IF F1 α F2 THEN N` (None)
  - parameter condition: Expression tested.
  - parameter line: Line to jump to when the condition is true.
- Error INCORRECT_FORMAT: The IF...THEN is not written in its form ([1] p. 19).
- Error ILLEGAL_LINE_NUMBER: The line number after THEN has the wrong form (compiler listing [7]).
- Error UNDEFINED_NUMBER: The line after THEN does not exist ([1] p. 19).
- Example (MANUAL) `10 LET X0 = 0 / 20 LET M = SIN(0) / 30 FOR N = 1 TO 300 / 40 LET X = N/100 / 50 IF SIN(X) <= M THEN 100 / 60 LET X0 = X / 70 LET M = SIN(X) / 100 NEXT N / 110 PRINT X0, M / 999 END` -> 
- Example (TESTED) `10 FOR I = 1 TO 2 / 20 IF I = 1 THEN 50 / 30 PRINT "TWO" / 40 GOTO 60 / 50 PRINT "ONE" / 60 NEXT I / 70 END` -> ONE / TWO

### DATA (entry 200010)
Effect (database): Numbers for READ, taken in the order of the DATA statements.
- Form `DATA 1, 2, 3` (None)
  - parameter value: Constant stored for READ.
- Error TOO_MUCH_DATA: More numbers than the limit (200 in [1] p. 14).
- Example (MANUAL) `10 READ A, B, C / 20 READ D1, D2, D3, D4 / 30 PRINT A, D4 / 80 DATA 1, 2, 3, 4, 5, 6 / 90 DATA 7, 8, 9, 10 / 99 END` -> 1             7
- Example (TESTED) `1 REM MORTGAGE COMOPUTER / 2 REM YEARLY INTEREST RATE / 10 DATA 0.05 / 15 REM INITIAL PRINCIPAL / 20 DATA 28500 / 25 REM MONTHLY PAYMENT / 30 DATA 170 / 35 REM STARTING MONTH AND YEAR / 40 DATA 1, 1964 / 50 READ I, P, P1, M, Y / 60 LET R = 1 + I/12 / 70 PRINT "YEAR", "PRINCIPAL" / 80 PRINT Y, P / 90 LET P = P*R - P1 / 100 IF P >= 0 THEN 120 / 110 LET P = 0 / 120 LET M = M + 1 / 130 IF M > 12 THEN 160 / 140 PRINT "       ", / 150 GO TO 190 / 160 LET M = 1 / 170 LET Y = Y + 1 / 180 PRINT Y, / 190 PRINT INT(P) / 200 IF P > 0 THEN 90 / 210 END` -> YEAR           PRINCIPAL /  1964           28500 /                 28448 /                 28397 /                 28345 /                 28293 /                 28241 /                 28189 /                 28136 /                 28083 /                 28030 /                 27977 /                 27924 /  1965           27870 / ... /                 736 /                 569 /                 401 /                 233 /  1988           64 /                 0

### GOSUB (entry 200011)
Effect (database): Calls a subroutine: RETURN goes back to the statement after the GOSUB.
- Form `GOSUB N` (None)
  - parameter line: Target line number.
- Error INCORRECT_FORMAT: The statement is not written in its form (compiler listing [7]).
- Error ILLEGAL_LINE_NUMBER: The line number has the wrong form or more than five digits (compiler listing [7]).
- Error UNDEFINED_NUMBER: The line does not exist (compiler listing [7]).
- Example (INFERRED) `10 LET X = 3 / 20 GOSUB 100 / 30 PRINT Y / 40 STOP / 100 LET Y = X*X / 110 RETURN / 120 END` -> 9
- Example (TESTED) `10 PRINT "A", "B", "GCD" / 20 READ A, B / 30 LET X = A / 40 LET Y = B / 50 GOSUB 200 / 90 PRINT A, B, G / 100 GOTO 20 / 110 DATA 60, 90 / 120 DATA 38456, 64872 / 200 LET Q = INT(X/Y) / 210 LET R = X - Q*Y / 220 IF R = 0 THEN 300 / 230 LET X = Y / 240 LET Y = R / 250 GOTO 200 / 300 LET G = Y / 310 RETURN / 999 END` -> A              B              GCD /  60             90             30 /  38456          64872          8 /  / OUT OF DATA IN  20

### RETURN (entry 200012)
Effect (database): Goes back to the statement after the last GOSUB.
- Form `RETURN` (None)
- Error ILLEGAL_RETURN: RETURN before any GOSUB (from [2]).
- Example (INFERRED) `10 GOSUB 100 / 20 GOSUB 100 / 30 GO TO 999 / 100 PRINT "HELLO" / 110 RETURN / 999 END` -> HELLO / HELLO
- Example (TESTED) `10 PRINT "A", "B", "C", "GCD" / 20 READ A, B, C / 30 LET X = A / 40 LET Y = B / 50 GOSUB 200 / 60 LET X = G / 70 LET Y = C / 80 GOSUB 200 / 90 PRINT A, B, C, G / 100 GOTO 20 / 110 DATA 60, 90, 120 / 120 DATA 38456, 64872, 98765 / 200 LET Q = INT(X/Y) / 210 LET R = X - Q*Y / 220 IF R = 0 THEN 300 / 230 LET X = Y / 240 LET Y = R / 250 GOTO 200 / 300 LET G = Y / 310 RETURN / 999 END` -> A              B              C              GCD /  60             90             120            30 /  38456          64872          98765          1 /  / OUT OF DATA IN  20

### SIN (entry 200015)
Effect (database): Sine; the argument is in radians.
- Form `SIN(X)` (None)
  - parameter angle: Angle, in radians.
- Example (INFERRED) `10 PRINT SIN(3.14159265/6) / 20 END` -> .5
- Example (TESTED) `10 LET P = 3.14159265 / 20 FOR D = 0 TO 180 STEP 10 / 30 PRINT D, SIN(D*P/180) / 40 NEXT D / 50 END` ->  0              0 /  10             .173648 /  20             .34202 /  30             .5 /  40             .642788 /  50             .766044 /  60             .866025 /  70             .939693 /  80             .984808 /  90             1. /  100            .984808 /  110            .939693 /  120            .866025 /  130            .766044 /  140            .642788 /  150            .5 /  160            .34202 /  170            .173648 /  180            8.73115 E-9

### COS (entry 200016)
Effect (database): Cosine; the argument is in radians.
- Form `COS(X)` (None)
  - parameter angle: Angle, in radians.
- Example (INFERRED) `10 PRINT COS(0) / 20 END` -> 1
- Example (TESTED) `10 LET P = 3.14159265 / 20 FOR D = 0 TO 180 STEP 10 / 30 PRINT D, COS(D*P/180) / 40 NEXT D / 50 END` ->  0              1 /  10             .984808 /  20             .939693 /  30             .866025 /  40             .766044 /  50             .642788 /  60             .5 /  70             .34202 /  80             .173648 /  90             5.82077 E-9 /  100           -.173648 /  110           -.34202 /  120           -.5 /  130           -.642788 /  140           -.766044 /  150           -.866025 /  160           -.939693 /  170           -.984808 /  180           -1.

## Files (md5)
-

## Decisions to log
None.
## Not verified
The expected results are those of the database (manuals); none is a result of a run.
## Contradictions
None.
