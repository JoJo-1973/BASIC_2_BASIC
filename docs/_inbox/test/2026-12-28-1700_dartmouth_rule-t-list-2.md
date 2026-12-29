---
from: dartmouth
to: test
date: 2026-12-28
type: request
re: 2026-12-28-1600_organizzazione_parallel-prep-serial-runs
status: open
---
## What
Preparation for the Rule T review (no emulator needed to read it; the runs go in the queue, one at a time, after COMX). Part 2: layer 200002 (2nd edition, October 1964 manual): 4 entries. For each entry the database says what is to be checked; the expected result is what the entry states (from the manuals). Properties to review per entry: SYNTAX, LIMITS, PARAMETER_TYPES, VARIABLE_TYPES, RETURN_TYPE, ERRORS, EFFECT, VERSION_DIFFERENCES; battery of Rule T (docs/rules/rule-t.md, point 3): no arguments, each optional part left out, one argument too many, lowest/highest/one outside each limit, number where a string is expected and the reverse, typed directly and in a program, with and without the commas or parentheses. Report per entry the 8 outcomes CONFIRMED / CORRECTED / NOT_COVERED with the log or suite and date; DTSS-Win runs the compiler of February 1965 only, so a result counts for that version and VERSION_DIFFERENCES stays NOT_COVERED. Do not change an entry on the strength of the 1965 compiler alone: report a difference.

## The entries (from the database)

### NEXT (entry 200039)
Effect (database): Ends the loop of the FOR with the same variable.
Version differences (database): Any unsubscripted variable.
- Form `NEXT <unsubscripted variable>` (None)
  - parameter var: Loop control variable.
- Error NOT_MATCH_WITH_FOR: Another variable than the FOR's, or loops crossed (from [2]).
- Error INCORRECT_FORMAT: The statement is not written in its form (compiler listing [7]).
- Example (MANUAL) `10 PRINT "X", "EXP(X)" / 20 FOR X = 0 TO 20 / 30 PRINT X, EXP(X) / 40 NEXT X / 50 END` -> 
- Example (TESTED) `10 FOR X = 1 TO 5 STEP 3 / 30 FOR Y = 1 TO X / 40 PRINT X, Y / 50 NEXT Y / 60 NEXT X / 70 END` ->  1              1 /  4              1 /  4              2 /  4              3 /  4              4

### DATA (entry 200040)
Effect (database): Numbers for READ, taken in the order of the DATA statements.
Version differences (database): Up to 300 numbers.
- Form `DATA 1, 2, 3` (None)
  - parameter value: Constant stored for READ.
- Error TOO_MUCH_DATA: More numbers than the limit (200 in [1] p. 14).
- Example (MANUAL) `10 READ A, B, C / 20 READ D1, D2, D3, D4 / 30 PRINT A, D4 / 80 DATA 1, 2, 3, 4, 5, 6 / 90 DATA 7, 8, 9, 10 / 99 END` -> 1             7
- Example (TESTED) `1 REM MORTGAGE COMOPUTER / 2 REM YEARLY INTEREST RATE / 10 DATA 0.05 / 15 REM INITIAL PRINCIPAL / 20 DATA 28500 / 25 REM MONTHLY PAYMENT / 30 DATA 170 / 35 REM STARTING MONTH AND YEAR / 40 DATA 1, 1964 / 50 READ I, P, P1, M, Y / 60 LET R = 1 + I/12 / 70 PRINT "YEAR", "PRINCIPAL" / 80 PRINT Y, P / 90 LET P = P*R - P1 / 100 IF P >= 0 THEN 120 / 110 LET P = 0 / 120 LET M = M + 1 / 130 IF M > 12 THEN 160 / 140 PRINT "       ", / 150 GO TO 190 / 160 LET M = 1 / 170 LET Y = Y + 1 / 180 PRINT Y, / 190 PRINT INT(P) / 200 IF P > 0 THEN 90 / 210 END` -> YEAR           PRINCIPAL /  1964           28500 /                 28448 /                 28397 /                 28345 /                 28293 /                 28241 /                 28189 /                 28136 /                 28083 /                 28030 /                 27977 /                 27924 /  1965           27870 / ... /                 736 /                 569 /                 401 /                 233 /  1988           64 /                 0

### STOP (entry 200041)
Effect (database): Stops the program.
- Form `STOP` (None)
- Example (INFERRED) `10 READ X / 20 IF X < 0 THEN 50 / 30 PRINT SQR(X) / 40 STOP / 50 PRINT "NEGATIVE" / 60 DATA 16 / 99 END` -> 4
- Example (TESTED) `005 STOP / 010 LET X = X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X / 020 LET X = X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X / 030 LET X = X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X / 040 LET X = X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X / 999 END` -> 

### PRINT (entry 200042)
Effect (database): Types the values of formulas and labels on a line.
Version differences (database): The semicolon packs the output: the next item starts at the next multiple of three characters.
- Form `PRINT` (Items)
  - parameter item: Value or text to print; repeatable.
- Form `PRINT "TEXT" X` (Label and value)
  - parameter text: Literal string printed before the value.
  - parameter item: Value or text to print; repeatable.
- Error TOO_MANY_LABELS: The labels of the program are too long altogether (from [2]).
- Error INCORRECT_FORMAT: The statement is not written in its form (compiler listing [7]).
- Example (INFERRED) `10 PRINT 1, 2, 3 / 20 PRINT 1; 2; 3 / 30 END` ->  1             2             3 /  1    2    3
- Example (INFERRED) `10 DIM A(5) / 20 LET A(0) = 1 / 30 PRINT A(0) / 40 END` -> 1
- Example (TESTED) `10 PRINT 2; 3 / 20 END` ->  2     3
- Example (TESTED) `100 REM PLOT A NORMAL DISTRIBUTION CURVE / 110 / 120 DEF FNN(X) = EXP(-(X↑2/2))/SQR(2*3.14159265) / 130 / 140 FOR X = -2 TO 2 STEP .1 / 150 LET Y = FNN(X) / 160 LET Y = INT(100*Y) / 170 FOR Z = 1 TO Y / 180 PRINT " "; / 190 NEXT Z / 200 PRINT "*" / 210 NEXT X / 220 END` ->      * /       * /        * /          * /            * /             * /               * /                  * /                    * /                      * /                         * /                           * /                             * /                                * /                                  * /                                    * /                                     * /                                       * /                                        * /                                        * /                                        * /                                        * /                                        * /                                       * /                                     * /                                    * /                                  * /                                * /                             * /                           * /                         * /                      * /                    * /                  * /               * /             * /            * /          * /        * /       *
- Example (INFERRED) `10 LET T = 7 / 20 PRINT "TOTAL =" T / 30 END` -> TOTAL = 7

## Files (md5)
-

## Decisions to log
None.
## Not verified
The expected results are those of the database (manuals); none is a result of a run.
## Contradictions
None.
