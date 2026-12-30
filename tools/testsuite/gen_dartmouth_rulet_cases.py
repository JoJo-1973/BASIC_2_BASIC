"""Appends the Rule T battery cases for DTSS-Win to tests/dartmouth/tests.json (block Z, ids `Z<n> <entry>: <what>`).
Requests: messages of the chat Dartmouth 2026-12-28-1700 (lists 1a, 1b, 2, 3: 28 entries of layers 200001, 200002, 200003) and 1710
(minimum line number, TAB and ON with a negative argument); the battery is point 3 of docs/rules/rule-t.md. The 28 entries are about
20 distinct statements and functions (PRINT, NEXT, DATA, SQR, EXP, RETURN appear in more than one edition: the compiler of
February 1965 is the same, one program serves every layer).

Rule: a generator removes only the cases of its own block (D-0524). Programs already in tests.json (same text) are not added again.
Each case is an observation: expected = what DTSS-Win prints. INPUT cases carry `inputs` (the lines typed after RUN by RUN_DTSS.ps1).
Typing a statement directly is not possible on DTSS-Win (every statement needs a line number): the program form only.

  python tools/testsuite/gen_dartmouth_rulet_cases.py --dry   (counts)
  python tools/testsuite/gen_dartmouth_rulet_cases.py         (writes tests.json)
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "dartmouth", "tests.json")
BLOCK = "Z-rulet"
SRC = ("Rule T battery (docs/rules/rule-t.md point 3) of the 28 entries listed by the chat Dartmouth, messages 2026-12-28-1700 (lists 1a, 1b, 2, 3); "
       "expected = OBSERVED on DTSS-Win (compiler of February 1965)")
OBS = " [observation: expected = what DTSS-Win prints; report every output line and whether the program runs on]"

CASES = []   # (entry, what, lines, extra)


def add(entry, what, lines, **extra):
    CASES.append((entry, what, lines, extra))


def prog(*body, end=True):
    lines = ["%d %s" % (10 * (i + 1), l) for i, l in enumerate(body)]
    if end:
        lines.append("999 END")
    return lines


# ---- PRINT (entries 200002, 200042, 200059)
for what, body in [
    ("no item", ["PRINT"]),
    ("two numbers without a separator", ["PRINT 1 2"]),
    ("two variables without a separator", ["LET A = 1", "LET B = 2", "PRINT A B"]),
    ("two labels without a separator", ['PRINT "A" "B"']),
    ("label then number without a separator", ['PRINT "A" 1']),
    ("semicolon between numbers", ["PRINT 1;2"]),
    ("trailing comma", ["PRINT 1,", 'PRINT "NEXT"']),
    ("trailing semicolon", ["PRINT 1;", 'PRINT "NEXT"']),
    ("leading comma", ["PRINT ,1"]),
    ("two commas in a row", ["PRINT 1,,2"]),
    ("two semicolons in a row", ["PRINT 1;;2"]),
    ("label not closed", ['PRINT "A']),
    ("empty label", ['PRINT ""', 'PRINT "X"']),
    ("label plus number", ['PRINT "A"+1']),
    ("number plus label", ['PRINT 1+"A"']),
    ("string variable", ["PRINT A$"]),
    ("number in parentheses", ["PRINT (1)"]),
    ("two numbers in parentheses", ["PRINT (1,2)"]),
    ("ten numbers", ["PRINT 1,2,3,4,5,6,7,8,9,10"]),
    ("twenty-five numbers", ["PRINT " + ",".join(str(i) for i in range(1, 26))]),
    ("label of 60 characters", ['PRINT "' + "A" * 60 + '"']),
    ("label of 100 characters", ['PRINT "' + "A" * 100 + '"']),
    ("quote inside a label", ['PRINT "A"B"']),
    ("label with digits and signs", ['PRINT "A1+B2=C3"']),
    ("expression items", ["PRINT 1+2, 3*4, 8/2, 2^3"]),
    ("PRINT 1E38 and 1E39", ["PRINT 1E38", "PRINT 1E39"]),
    ("PRINT 1E-38 and 1E-39", ["PRINT 1E-38", "PRINT 1E-39"]),
    ("PRINT -1E38", ["PRINT -1E38"]),
]:
    add("PRINT", what, prog(*body))

# ---- FOR (entry 200004)
for what, body in [
    ("FOR alone", ["FOR", "NEXT I"]),
    ("FOR with the variable only", ["FOR I", "NEXT I"]),
    ("FOR without the first value", ["FOR I =", "NEXT I"]),
    ("FOR without TO", ["FOR I = 1", "NEXT I"]),
    ("FOR TO without the limit", ["FOR I = 1 TO", "NEXT I"]),
    ("STEP without a value", ["FOR I = 1 TO 3 STEP", "PRINT I", "NEXT I"]),
    ("STEP with two values", ["FOR I = 1 TO 3 STEP 1 2", "PRINT I", "NEXT I"]),
    ("STEP with two values and a comma", ["FOR I = 1 TO 3 STEP 1, 2", "PRINT I", "NEXT I"]),
    ("string variable", ["FOR A$ = 1 TO 3", "PRINT A$", "NEXT A$"]),
    ("string literal as the variable", ['FOR "A" = 1 TO 3', "NEXT A"]),
    ("number as the variable", ["FOR 1 = 1 TO 3", "NEXT I"]),
    ("string as the first value", ['FOR I = "A" TO 3', "PRINT I", "NEXT I"]),
    ("string as the limit", ['FOR I = 1 TO "A"', "PRINT I", "NEXT I"]),
    ("negative step", ["FOR I = 3 TO 1 STEP -1", "PRINT I", "NEXT I"]),
    ("fractional step", ["FOR I = 1 TO 2 STEP .5", "PRINT I", "NEXT I"]),
    ("first value above the limit", ["FOR I = 5 TO 1", "PRINT I", "NEXT I", 'PRINT "AFTER"']),
    ("first value equals the limit", ["FOR I = 1 TO 1", "PRINT I", "NEXT I"]),
    ("non-integer limit", ["FOR I = 1 TO 2.5", "PRINT I", "NEXT I"]),
    ("expressions as bounds", ["FOR I = 1+1 TO 2*3", "PRINT I", "NEXT I"]),
    ("variable with a digit", ["FOR I1 = 1 TO 2", "PRINT I1", "NEXT I1"]),
    ("two-letter variable", ["FOR AB = 1 TO 2", "PRINT AB", "NEXT AB"]),
    ("explicit STEP 1", ["FOR I = 1 TO 3 STEP 1", "PRINT I", "NEXT I"]),
    ("FOR without NEXT", ["FOR I = 1 TO 3", "PRINT I"]),
    ("variable changed inside the loop", ["FOR I = 1 TO 5", "PRINT I", "LET I = 10", "NEXT I", "PRINT I"]),
    ("limit changed inside the loop", ["LET L = 3", "FOR I = 1 TO L", "PRINT I", "LET L = 5", "NEXT I"]),
]:
    add("FOR...TO...STEP", what, prog(*body))

# ---- NEXT (entries 200005, 200039)
for what, body in [
    ("NEXT without a variable", ["FOR I = 1 TO 2", "NEXT"]),
    ("NEXT with two variables", ["FOR I = 1 TO 2", "FOR J = 1 TO 2", "NEXT J I"]),
    ("NEXT with two variables and a comma", ["FOR I = 1 TO 2", "FOR J = 1 TO 2", "NEXT J, I"]),
    ("NEXT with a number", ["FOR I = 1 TO 2", "NEXT 1"]),
    ("NEXT with a string literal", ["FOR I = 1 TO 2", 'NEXT "I"']),
    ("NEXT with a string variable", ["FOR I = 1 TO 2", "NEXT A$"]),
    ("NEXT with an expression", ["FOR I = 1 TO 2", "NEXT I+1"]),
    ("NEXT of another variable", ["FOR I = 1 TO 2", "NEXT J"]),
    ("crossed loops", ["FOR I = 1 TO 2", "FOR J = 1 TO 2", "NEXT I", "NEXT J"]),
    ("NEXT before FOR", ["NEXT I", "FOR I = 1 TO 2", "NEXT I"]),
    ("NEXT twice", ["FOR I = 1 TO 2", "NEXT I", "NEXT I"]),
    ("NEXT in parentheses", ["FOR I = 1 TO 2", "NEXT (I)"]),
    ("NEXT outside the loop by GO TO", ["FOR I = 1 TO 2", "GO TO 60", "PRINT I", "NEXT I", "PRINT 99"]),
    ("loop variable after the loop", ["FOR I = 1 TO 3", "NEXT I", "PRINT I"]),
]:
    add("NEXT", what, prog(*body))

# ---- IF...THEN (entry 200007)
for what, body in [
    ("IF alone", ["IF", "PRINT 1"]),
    ("IF without a relation", ["IF 1 THEN 30", "PRINT 1"]),
    ("IF without the line", ["IF 1 = 1 THEN", "PRINT 1"]),
    ("IF without THEN", ["IF 1 = 1 30", "PRINT 1", "PRINT 2"]),
    ("THEN with two lines", ["IF 1 = 1 THEN 40 50", "PRINT 1", "PRINT 2"]),
    ("THEN with two lines and a comma", ["IF 1 = 1 THEN 40, 50", "PRINT 1", "PRINT 2"]),
    ("THEN line 0", ["IF 1 = 1 THEN 0", "PRINT 1"]),
    ("THEN line 1", ["IF 1 = 1 THEN 1", "PRINT 1"]),
    ("THEN line 99999", ["IF 1 = 1 THEN 99999", "PRINT 1"]),
    ("THEN line 100000", ["IF 1 = 1 THEN 100000", "PRINT 1"]),
    ("THEN a variable", ["IF 1 = 1 THEN A", "PRINT 1"]),
    ("THEN a string literal", ['IF 1 = 1 THEN "30"', "PRINT 1"]),
    ("THEN a fractional line", ["IF 1 = 1 THEN 30.5", "PRINT 1"]),
    ("THEN an expression", ["IF 1 = 1 THEN 20+10", "PRINT 1"]),
    ("strings compared", ['IF "A" = "A" THEN 30', "PRINT 1", "PRINT 2"]),
    ("number against string", ['IF 1 = "A" THEN 30', "PRINT 1", "PRINT 2"]),
    ("string variable compared", ['LET A$ = "X"', 'IF A$ = "X" THEN 40', "PRINT 1", "PRINT 2"]),
    ("relation <>", ["IF 1 <> 2 THEN 30", "PRINT 1", "PRINT 2"]),
    ("relation ><", ["IF 1 >< 2 THEN 30", "PRINT 1", "PRINT 2"]),
    ("relation =<", ["IF 1 =< 2 THEN 30", "PRINT 1", "PRINT 2"]),
    ("relation =>", ["IF 2 => 1 THEN 30", "PRINT 1", "PRINT 2"]),
    ("relation <=", ["IF 1 <= 1 THEN 30", "PRINT 1", "PRINT 2"]),
    ("relation >=", ["IF 1 >= 1 THEN 30", "PRINT 1", "PRINT 2"]),
    ("relation <", ["IF 1 < 2 THEN 30", "PRINT 1", "PRINT 2"]),
    ("relation >", ["IF 2 > 1 THEN 30", "PRINT 1", "PRINT 2"]),
    ("two relations", ["IF 1 < 2 < 3 THEN 30", "PRINT 1", "PRINT 2"]),
    ("expressions on both sides", ["IF 1+1 = 4/2 THEN 30", "PRINT 1", "PRINT 2"]),
    ("condition in parentheses", ["IF (1 = 1) THEN 30", "PRINT 1", "PRINT 2"]),
    ("GO TO instead of THEN", ["IF 1 = 1 GO TO 30", "PRINT 1", "PRINT 2"]),
    ("equal within rounding", ["IF .1+.2 = .3 THEN 30", "PRINT 1", "PRINT 2"]),
    ("largest numbers compared", ["IF 1E38 > 9E37 THEN 30", "PRINT 1", "PRINT 2"]),
]:
    add("IF...THEN", what, prog(*body))

# ---- DATA / READ (entries 200010, 200040, 200060)
for what, body in [
    ("DATA without a value", ["DATA", "READ A", "PRINT A"]),
    ("values without commas", ["DATA 1 2 3", "READ A, B, C", "PRINT A, B, C"]),
    ("two commas in a row", ["DATA 1,,2", "READ A, B", "PRINT A, B"]),
    ("trailing comma", ["DATA 1,", "READ A", "PRINT A"]),
    ("leading comma", ["DATA ,1", "READ A", "PRINT A"]),
    ("a label as a value", ['DATA "A"', "READ A", "PRINT A"]),
    ("a variable name as a value", ["DATA A", "READ A", "PRINT A"]),
    ("an expression as a value", ["DATA 1+2", "READ A", "PRINT A"]),
    ("negative value", ["DATA -1", "READ A", "PRINT A"]),
    ("signed positive value", ["DATA +1", "READ A", "PRINT A"]),
    ("value 1E38", ["DATA 1E38", "READ A", "PRINT A"]),
    ("value 1E39", ["DATA 1E39", "READ A", "PRINT A"]),
    ("value 1E-39", ["DATA 1E-39", "READ A", "PRINT A"]),
    ("constant of 16 digits", ["DATA 1234567890123456", "READ A", "PRINT A"]),
    ("constant of 17 digits", ["DATA 12345678901234567", "READ A", "PRINT A"]),
    ("constant of 16 characters with a point", ["DATA .123456789012345", "READ A", "PRINT A"]),
    ("constant of 17 characters with a point", ["DATA .1234567890123456", "READ A", "PRINT A"]),
    ("DATA after END", ["READ A", "PRINT A", "END", "DATA 5"]),
    ("DATA in the middle", ["READ A", "DATA 7", "PRINT A"]),
    ("more READ than DATA", ["DATA 1", "READ A, B", "PRINT A, B"]),
    ("READ without a variable", ["DATA 1", "READ", "PRINT 1"]),
    ("READ a string variable", ["DATA 1", "READ A$", "PRINT 1"]),
    ("READ a string literal", ["DATA 1", 'READ "A"', "PRINT 1"]),
    ("READ an expression", ["DATA 1", "READ A+1", "PRINT 1"]),
    ("READ with two commas", ["DATA 1, 2", "READ A,, B", "PRINT A, B"]),
    ("two DATA lines", ["DATA 1, 2", "DATA 3, 4", "READ A, B, C, D", "PRINT A, B, C, D"]),
    ("READ without DATA", ["READ A", "PRINT A"]),
]:
    add("DATA", what, prog(*body, end=False) if what == "DATA after END" else prog(*body))

# ---- GOSUB / RETURN (entries 200011, 200012, 200058)
for what, body in [
    ("GOSUB alone", ["GOSUB", "PRINT 1"]),
    ("GOSUB with two lines", ["GOSUB 40 50", "STOP", "PRINT 1", "RETURN"]),
    ("GOSUB with two lines and a comma", ["GOSUB 40, 50", "STOP", "PRINT 1", "RETURN"]),
    ("GOSUB a variable", ["GOSUB A", "PRINT 1"]),
    ("GOSUB a string literal", ['GOSUB "30"', "PRINT 1"]),
    ("GOSUB line 0", ["GOSUB 0", "PRINT 1"]),
    ("GOSUB line 1", ["GOSUB 1", "PRINT 1"]),
    ("GOSUB line 99999", ["GOSUB 99999", "PRINT 1"]),
    ("GOSUB line 100000", ["GOSUB 100000", "PRINT 1"]),
    ("GOSUB a negative line", ["GOSUB -1", "PRINT 1"]),
    ("GOSUB a fractional line", ["GOSUB 30.5", "PRINT 1"]),
    ("GOSUB an expression", ["GOSUB 20+20", "STOP", "PRINT 1", "RETURN"]),
    ("GOSUB in parentheses", ["GOSUB (40)", "STOP", "PRINT 1", "RETURN"]),
    ("GOSUB written GO SUB", ["GO SUB 40", "STOP", "PRINT 1", "RETURN"]),
    ("GOSUB to its own line", ["GOSUB 10", "PRINT 1"]),
    ("GOSUB twice then RETURN twice", ["GOSUB 50", "GOSUB 50", "STOP", "PRINT 1", "RETURN"]),
    ("RETURN as the first statement", ["RETURN", "PRINT 1"]),
    ("RETURN with a line", ["GOSUB 40", "STOP", "PRINT 1", "RETURN 20"]),
    ("RETURN with a comma", ["GOSUB 40", "STOP", "PRINT 1", "RETURN,"]),
    ("RETURN twice after one GOSUB", ["GOSUB 40", "STOP", "RETURN", "RETURN"]),
    ("RETURN inside a FOR", ["GOSUB 40", "STOP", "FOR I = 1 TO 2", "RETURN", "NEXT I"]),
    ("RETURN reached by flow", ["PRINT 1", "RETURN"]),
    ("RETURN in the main flow after a call", ["GOSUB 40", "RETURN", "STOP", "PRINT 1", "RETURN"]),
]:
    add("GOSUB", what, prog(*body))

# ---- STOP (entry 200041)
for what, body in [
    ("STOP with a value", ["STOP 1", "PRINT 2"]),
    ("STOP with a comma", ["STOP,", "PRINT 2"]),
    ("STOP before END", ["PRINT 1", "STOP"]),
    ("STOP and no END", None),
]:
    if body is None:
        add("STOP", what, ["10 PRINT 1", "20 STOP"], no_end=True)
    else:
        add("STOP", what, prog(*body))

# ---- functions: SIN COS TAN ATN EXP LOG SQR ABS INT (entries 200015..200022, 200024, 200053, 200055)
ARGS = {
    "SIN": ["0", "1", "-1", "1E-38", "1E-39", "1E10", "1E38", "-1E38", "1E39", "3.14159265"],
    "COS": ["0", "1", "-1", "1E-38", "1E-39", "1E10", "1E38", "-1E38", "1E39", "3.14159265"],
    "TAN": ["0", "1", "-1", "1.5707963", "1.57079633", "1E10", "1E38", "-1E38", "1E-38"],
    "ATN": ["0", "1", "-1", "1E38", "-1E38", "1E-38", "1E-39", "1E39"],
    "EXP": ["0", "1", "-1", "87", "88", "89", "-87", "-88", "-89", "-100", "1E38"],
    "LOG": ["1", "2", "0", "-1", "1E38", "1E-38", "1E-39", "1E39", ".5"],
    "SQR": ["0", "1", "2", "-1", "1E38", "1E-38", "1E-39", "-1E38", "1E39"],
    "ABS": ["0", "1", "-1", "1E38", "-1E38", "1E-38", "-1E-38", "1E39"],
    "INT": ["0", "2.5", "-2.5", "-.5", ".5", "1E38", "-1E38", "1E10+.5", "999999.5", "-999999.5"],
}
for fn, args in ARGS.items():
    add(fn, "no argument", prog("PRINT %s" % fn))
    add(fn, "empty parentheses", prog("PRINT %s()" % fn))
    add(fn, "two arguments", prog("PRINT %s(1,2)" % fn))
    add(fn, "no parentheses", prog("LET X = 1", "PRINT %s X" % fn))
    add(fn, "closing parenthesis missing", prog("PRINT %s(1" % fn))
    add(fn, "opening parenthesis missing", prog("PRINT %s 1)" % fn))
    add(fn, "string literal argument", prog('PRINT %s("A")' % fn))
    add(fn, "string variable argument", prog('LET A$ = "A"', "PRINT %s(A$)" % fn))
    add(fn, "expression argument", prog("PRINT %s(1+1)" % fn))
    add(fn, "nested call", prog("PRINT %s(%s(1))" % (fn, fn)))
    add(fn, "no space between the name and the parenthesis", prog("PRINT %s (1)" % fn))
    add(fn, "name followed by letters", prog("PRINT %sX(1)" % fn))
    add(fn, "value in a variable", prog("LET X = 1", "PRINT %s(X)" % fn))
    add(fn, "argument limits as constants", prog(*["PRINT %s(%s)" % (fn, a) for a in args]))
    for a in args:   # a constant outside the range may stop the compile of the whole program: those run alone; the others are in the combined program
        if "E39" in a or "E-39" in a:
            add(fn, "argument %s as a constant alone" % a, prog("PRINT %s(%s)" % (fn, a)))
    add(fn, "argument limits through a variable", prog(*sum([["LET X = %s" % a, "PRINT %s(X)" % fn] for a in args], [])))

# ---- RND (entry 200023)
for what, body in [
    ("no argument", ["PRINT RND"]),
    ("empty parentheses", ["PRINT RND()"]),
    ("two arguments", ["PRINT RND(1,2)"]),
    ("argument 0", ["PRINT RND(0)", "PRINT RND(0)"]),
    ("argument 1", ["PRINT RND(1)", "PRINT RND(1)"]),
    ("argument -1", ["PRINT RND(-1)", "PRINT RND(-1)"]),
    ("argument 1E38", ["PRINT RND(1E38)"]),
    ("string argument", ['PRINT RND("A")']),
    ("argument a variable", ["LET X = 5", "PRINT RND(X)", "PRINT RND(X)"]),
    ("value range over 200 draws", ["LET M = 0", "LET N = 1", "FOR I = 1 TO 200", "LET R = RND(1)", "IF R > M THEN 90", "IF R < N THEN 100", "GO TO 110",
                                    "LET M = R", "GO TO 110", "LET N = R", "NEXT I", "PRINT N, M"]),
]:
    add("RND", what, prog(*body) if what != "value range over 200 draws" else
        ["10 LET M = 0", "20 LET N = 1", "30 FOR I = 1 TO 200", "40 LET R = RND(1)", "50 IF R > M THEN 80", "60 IF R < N THEN 100", "70 GO TO 110",
         "80 LET M = R", "90 GO TO 60", "100 LET N = R", "110 NEXT I", "120 PRINT N, M", "999 END"])

# ---- unary minus (entry 200027)
for what, body in [
    ("minus alone", ["PRINT -"]),
    ("minus before a number", ["PRINT -5"]),
    ("minus, space, number", ["PRINT - 5"]),
    ("two minus signs", ["PRINT --5"]),
    ("subtract a negative", ["PRINT 3--2"]),
    ("subtract a negative with a space", ["PRINT 3 - -2"]),
    ("minus before a variable", ["LET A = 4", "PRINT -A"]),
    ("minus before a string", ['PRINT -"A"']),
    ("minus before parentheses", ["PRINT -(1+2)"]),
    ("negative exponent", ["PRINT 2^-1"]),
    ("minus and a power", ["PRINT -2^2"]),
    ("minus before a function", ["PRINT -SIN(0)", "PRINT -SQR(4)"]),
    ("LET with a negative", ["LET A = -5", "PRINT A"]),
    ("trailing minus", ["PRINT 5-"]),
    ("chain of subtractions", ["PRINT 1-2-3"]),
    ("minus then plus", ["PRINT 10-+2"]),
    ("negative zero", ["PRINT -0", "PRINT 0-0"]),
    ("lowest number", ["PRINT -1E38", "PRINT -1E39"]),
    ("negative result of a difference", ["PRINT 5-7", "PRINT -5-7"]),
]:
    add("-", what, prog(*body))

# ---- INPUT (entry 200043); answers are typed after RUN
for what, body, inputs in [
    ("INPUT alone", ["INPUT", "PRINT 1"], ["1"]),
    ("one number", ["INPUT A", "PRINT A"], ["5"]),
    ("two numbers on one line", ["INPUT A, B", "PRINT A, B"], ["1,2"]),
    ("two numbers on two lines", ["INPUT A, B", "PRINT A, B"], ["1", "2"]),
    ("too few answers", ["INPUT A, B", "PRINT A, B"], ["1", ""]),
    ("too many answers", ["INPUT A", "PRINT A"], ["1,2"]),
    ("a letter as the answer", ["INPUT A", "PRINT A"], ["ABC"]),
    ("an empty answer", ["INPUT A", "PRINT A"], [""]),
    ("answer with an exponent", ["INPUT A", "PRINT A"], ["1E2"]),
    ("answer too large", ["INPUT A", "PRINT A"], ["1E39"]),
    ("negative answer", ["INPUT A", "PRINT A"], ["-5"]),
    ("decimal answer", ["INPUT A", "PRINT A"], [".5"]),
    ("a string variable", ["INPUT A$", "PRINT A$"], ["X"]),
    ("a string literal as the target", ['INPUT "A"', "PRINT 1"], ["1"]),
    ("a number as the target", ["INPUT 1", "PRINT 1"], ["1"]),
    ("two targets without a comma", ["INPUT A B", "PRINT A, B"], ["1,2"]),
    ("a trailing comma", ["INPUT A,", "PRINT A"], ["1"]),
    ("an expression as the target", ["INPUT A+1", "PRINT 1"], ["1"]),
    ("two INPUT statements", ["INPUT A", "INPUT B", "PRINT A, B"], ["1", "2"]),
]:
    add("INPUT", what, ["5 REM " + what.upper()] + prog(*body), inputs=inputs)   # the REM makes each answer set a program of its own

# ---- minimum and maximum line numbers, and the 1710 cases
for what, lines in [
    ("a line numbered 0", ["0 PRINT 1", "10 PRINT 2", "999 END"]),
    ("a line numbered 1", ["1 PRINT 1", "999 END"]),
    ("lines 1 and 2", ["1 PRINT 1", "2 PRINT 2", "999 END"]),
    ("a line numbered 99999", ["10 PRINT 1", "99999 END"]),
    ("a line numbered 100000", ["10 PRINT 1", "100000 END"]),
    ("a line numbered 00010", ["00010 PRINT 1", "999 END"]),
    ("a fractional line number", ["10.5 PRINT 1", "999 END"]),
    ("a line number repeated", ["10 PRINT 1", "10 PRINT 2", "999 END"]),
    ("lines out of order", ["20 PRINT 2", "10 PRINT 1", "999 END"]),
    ("line numbers 1 to 5 in a loop", ["1 FOR I = 1 TO 2", "2 PRINT I", "3 NEXT I", "4 END"]),
]:
    add("line number", what, lines)
for what, body in [
    ("TAB(-1.5)", ['PRINT TAB(-1.5); "A"']),
    ("TAB(-1)", ['PRINT TAB(-1); "A"']),
    ("TAB(-.5)", ['PRINT TAB(-.5); "A"']),
    ("TAB(0)", ['PRINT TAB(0); "A"']),
    ("TAB(1.5)", ['PRINT TAB(1.5); "A"']),
    ("TAB(2.5)", ['PRINT TAB(2.5); "A"']),
    ("ON -1.5 GO TO", ["ON -1.5 GO TO 40, 50", 'PRINT "NONE"', "STOP", 'PRINT "L1"', 'PRINT "L2"']),
    ("ON -.5 GO TO", ["ON -.5 GO TO 40, 50", 'PRINT "NONE"', "STOP", 'PRINT "L1"', 'PRINT "L2"']),
    ("ON 0 GO TO", ["ON 0 GO TO 40, 50", 'PRINT "NONE"', "STOP", 'PRINT "L1"', 'PRINT "L2"']),
    ("ON 1.5 GO TO", ["ON 1.5 GO TO 40, 50", 'PRINT "NONE"', "STOP", 'PRINT "L1"', 'PRINT "L2"']),
    ("ON 2.5 GO TO", ["ON 2.5 GO TO 40, 50", 'PRINT "NONE"', "STOP", 'PRINT "L1"', 'PRINT "L2"']),
    ("ON 3 GO TO", ["ON 3 GO TO 40, 50", 'PRINT "NONE"', "STOP", 'PRINT "L1"', 'PRINT "L2"']),
]:
    add("TAB and ON", what, prog(*body))


def build():
    out = []
    n = 0
    for entry, what, lines, extra in CASES:
        n += 1
        c = {"id": "Z%d %s: %s" % (n, entry, what), "machines": ["3"], "lines": lines, "title": "%s: %s" % (entry, what),
             "description": "Rule T battery, entry %s: %s." % (entry, what) + OBS, "source": SRC, "covers": []}
        c.update(extra)
        out.append(c)
    return out


def key(c):
    return "\n".join(x.replace("\u2191", "^") for x in c["lines"])


def main(argv):
    cases = json.load(open(PATH, encoding="utf-8"))
    cases = [c for c in cases if c.get("block") != BLOCK and not (c["id"].startswith("Z") and c.get("rulet"))]
    seen = {key(c) for c in cases}
    new, dup = [], 0
    for c in build():
        k = key(c)
        if k in seen:
            dup += 1
            continue
        seen.add(k)
        c["block"] = BLOCK
        c["rulet"] = True
        new.append(c)
    print("%d cases built, %d already in tests.json (same program), %d to add" % (len(new) + dup, dup, len(new)))
    if "--dry" in argv:
        return 0
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(cases + new, indent=1, ensure_ascii=False) + "\n")
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
