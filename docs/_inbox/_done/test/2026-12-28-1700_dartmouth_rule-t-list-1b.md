---
from: dartmouth
to: test
date: 2026-12-28
type: request
re: 2026-12-28-1600_organizzazione_parallel-prep-serial-runs
status: done
---
## What
Preparation for the Rule T review (no emulator needed to read it; the runs go in the queue, one at a time, after COMX). Part 1b: layer 200001 (1st edition, May 1964 manual): entries 10-18 of 18. For each entry the database says what is to be checked; the expected result is what the entry states (from the manuals). Properties to review per entry: SYNTAX, LIMITS, PARAMETER_TYPES, VARIABLE_TYPES, RETURN_TYPE, ERRORS, EFFECT, VERSION_DIFFERENCES; battery of Rule T (docs/rules/rule-t.md, point 3): no arguments, each optional part left out, one argument too many, lowest/highest/one outside each limit, number where a string is expected and the reverse, typed directly and in a program, with and without the commas or parentheses. Report per entry the 8 outcomes CONFIRMED / CORRECTED / NOT_COVERED with the log or suite and date; DTSS-Win runs the compiler of February 1965 only, so a result counts for that version and VERSION_DIFFERENCES stays NOT_COVERED. Do not change an entry on the strength of the 1965 compiler alone: report a difference.

## The entries (from the database)

### TAN (entry 200017)
Effect (database): Tangent; the argument is in radians.
- Form `TAN(X)` (None)
  - parameter angle: Angle, in radians.
- Example (INFERRED) `10 PRINT TAN(.785398) / 20 END` -> 1.
- Example (TESTED) `10 LET P = 3.14159265 / 20 FOR D = 0 TO 180 STEP 10 / 30 PRINT D, TAN(D*P/180) / 40 NEXT D / 50 END` ->  0              0 /  10             .176327 /  20             .36397 /  30             .57735 /  40             .8391 /  50             1.19175 /  60             1.73205 /  70             2.74748 /  80             5.67128 /  90             1.71799 E 8 /  100           -5.67128 /  110           -2.74748 /  120           -1.73205 /  130           -1.19175 /  140           -.8391 /  150           -.57735 /  160           -.36397 /  170           -.176327 /  180           -8.73115 E-9

### ATN (entry 200018)
Effect (database): Arc tangent, in radians.
- Form `ATN(X)` (None)
  - parameter expr: Numeric expression the function is applied to.
- Example (INFERRED) `10 PRINT 4*ATN(1) / 20 END` -> 3.14159
- Example (TESTED) `10 LET P1 = 3.14159265 / 20 FOR T = -5 TO 5 / 30 PRINT ATN(T)*180/P1 / 40 NEXT T / 50 END` -> -78.6901 / -75.9638 / -71.5651 / -63.435 / -45. /  0 /  45 /  63.4349 /  71.5651 /  75.9638 /  78.6901

### EXP (entry 200019)
Effect (database): e raised to the argument.
- Form `EXP(A)` (None)
  - parameter expr: Numeric expression the function is applied to.
- Example (INFERRED) `10 PRINT EXP(1) / 20 END` -> 2.71828
- Example (TESTED) `10 FOR X = -1 TO 1 STEP .5 / 20 PRINT X, EXP(X) / 30 NEXT X / 40 END` -> -1              .367879 / -.5             .606531 /  0              1 /  .5             1.64872 /  1              2.71828

### LOG (entry 200020)
Effect (database): Natural logarithm.
- Form `LOG(A)` (None)
  - parameter expr: Numeric expression the function is applied to.
- Example (MANUAL) `10 PRINT "AVERAGE OF 100 LOGS" / 20 LET S = 0 / 30 FOR N = 1 TO 100 / 40 LET S = S + FNL(N) / 50 NEXT N / 60 LET S = S/100 / 70 PRINT S / 80 DEF FNL(Z) = LOG(Z)/LOG(10) / 99 END` -> AVERAGE OF 100 LOGS / 1.5797
- Example (TESTED) `10 FOR X = 1 TO 10 / 20 PRINT X, LOG(X), LOG(X)/LOG(10) / 30 NEXT X / 40 END` ->  1              0              0 /  2              .693147        .30103 /  3              1.09861        .477121 /  4              1.38629        .60206 /  5              1.60944        .69897 /  6              1.79176        .778151 /  7              1.94591        .845098 /  8              2.07944        .90309 /  9              2.19722        .954243 /  10             2.30259        1

### SQR (entry 200021)
Effect (database): Square root of the absolute value of the argument.
- Form `SQR(A)` (None)
  - parameter expr: Numeric expression the function is applied to.
- Example (INFERRED) `10 PRINT SQR(-4) / 20 END` -> SQUARE ROOT OF NEGATIVE NUMBER IN 10 / 2
- Example (TESTED) `10 FOR X = 0 TO 10 / 20 PRINT X, SQR(X) / 30 NEXT X / 40 END` ->  0              0 /  1              1 /  2              1.41421 /  3              1.73205 /  4              2 /  5              2.23607 /  6              2.44949 /  7              2.64575 /  8              2.82843 /  9              3 /  10             3.16228

### ABS (entry 200022)
Effect (database): Absolute value.
- Form `ABS(X)` (None)
  - parameter expr: Numeric expression the function is applied to.
- Example (INFERRED) `10 PRINT ABS(-3.5) / 20 END` -> 3.5
- Example (TESTED) `10 FOR N = -10 TO 10 STEP 2 / 15 LET X = N/3 / 20 PRINT X, ABS(X) / 30 NEXT N / 40 END` -> -3.33333        3.33333 / -2.66667        2.66667 / -2              2 / -1.33333        1.33333 / -.666667        .666667 /  0              0 /  .666667        .666667 /  1.33333        1.33333 /  2              2 /  2.66667        2.66667 /  3.33333        3.33333

### RND (entry 200023)
Effect (database): Random number between 0 and 1.
- Form `RND(X)` (None)
  - parameter dummy: Not used, the function ignores it.
- Example (INFERRED) `10 FOR I = 1 TO 3 / 20 PRINT RND(0), / 30 NEXT I / 40 END` -> 
- Example (TESTED) `10 LET T = 3 / 15 FOR N = 1 TO T / 20 PRINT RND(0) / 30 NEXT N / 40 END` ->  .746478 /  .196324 /  4.12519 E-2

### INT (entry 200024)
Effect (database): Integer part, truncated towards zero.
- Form `INT(X)` (None)
  - parameter expr: Numeric expression the function is applied to.
- Example (MANUAL) `10 PRINT INT(7.8), INT(-7.8) / 20 END` -> 7            -7
- Example (TESTED) `10 FOR N = -10 TO 10 STEP 2 / 15 LET X = N/3 / 20 PRINT X, INT(X) / 30 NEXT N / 40 END` -> -3.33333       -3 / -2.66667       -2 / -2             -2 / -1.33333       -1 / -.666667        0 /  0              0 /  .666667        0 /  1.33333        1 /  2              2 /  2.66667        2 /  3.33333        3

### - (entry 200027)
Effect (database): Change of sign and subtraction.
- Form `None` (Change of sign)
  - parameter operand: Operand of a unary operator.
- Form `None` (Subtraction)
  - parameter left: Left operand.
  - parameter right: Right operand.
- Example (INFERRED) `10 LET X = 3 / 20 PRINT -X↑2 / 30 END` -> 9
- Example (TESTED) `10 LET S = 2 - 5 / 20 PRINT S / 30 END` -> -3

## Files (md5)
-

## Decisions to log
None.
## Not verified
The expected results are those of the database (manuals); none is a result of a run.
## Contradictions
None.
