"""Block B30-rulet (ids XH...): the battery of Rule T (docs/rules/rule-t.md) for the 15 COMX core entries with a TESTED fact:
+  <  <=  <>  =  >  >=  CALL  DOS  FORMAT  MEM  POUT  STR$  TOUT  USR  (layer 500001, bare PAL machine; DOS also on the box).
Per entry: no argument, optional part left out, one argument too many, lowest / highest / outside a limit, number against string, literal against variable,
direct and in a program, with and without parentheses or commas. Each case keeps its output short after CPOS(0,0):CLS on one line.
The results go into data/sources/comx35/coverage_rulet.csv (case, entry, property, input, result, error number)."""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
T = "MC6845|1870|COMX|VIS"
Q = '"'
CL = "CPOS(0,0):CLS"
BP = {"base": "bare_pal", "shot_title": T}
BX = {"base": "box", "shot_title": T}
CASES = []


def add(entry, prop, title, keys, **ex):
    c = {"id": "XH%d %s: %s" % (len(CASES) + 1, entry, title), "machines": ["box"], "block": "B30-rulet", "title": "%s: %s" % (entry, title),
         "description": "Rule T battery, entry %s, property %s: %s [observation: screenshot; no printer]" % (entry, prop, title), "raw_keys": keys, "no_printer": True,
         "wait_s": 25, "screen_only": True, "covers": [], "rulet_entry": entry, "rulet_property": prop}
    c.update(ex or BP)
    CASES.append(c)


def D(entry, prop, title, cmds, **ex):
    add(entry, prop, title, [CL] + cmds, **ex)


def P(entry, prop, title, lines, **ex):
    add(entry, prop, title, ["NEW"] + lines + [CL, "RUN"], **ex)


def S(x):
    return Q + x + Q


# ---- + -------------------------------------------------------------------------------------------------------------------------------------------------
D("+", "SYNTAX", "numbers", ["PRINT 1+2", "PRINT -1+2", "PRINT 1+-2", "PRINT 1+2+3"])
D("+", "SYNTAX", "missing right operand", ["PRINT 1+"])
D("+", "SYNTAX", "missing left operand", ["PRINT +1", "PRINT +"])
D("+", "SYNTAX", "double plus", ["PRINT 1++1", "PRINT 1+ +1"])
D("+", "PARAMETER_TYPES", "string plus string", ["PRINT " + S("A") + "+" + S("B"), "PRINT " + S("") + "+" + S("X")])
D("+", "PARAMETER_TYPES", "number plus string", ["PRINT 1+" + S("A")])
D("+", "PARAMETER_TYPES", "string plus number", ["PRINT " + S("A") + "+1"])
D("+", "VARIABLE_TYPES", "string variables", ["A$=" + S("AB"), "B$=" + S("CD"), "PRINT A$+B$", "C$=A$+B$:PRINT C$", "PRINT A$+" + S("!")])
D("+", "VARIABLE_TYPES", "number variables and integer variables", ["A=1.5:B=2", "PRINT A+B", "I%=3", "PRINT I%+A"])
D("+", "LIMITS", "integer range", ["PRINT 32766+1", "PRINT 32767+1", "PRINT 32768+1", "PRINT 65535+1", "PRINT 65536+1"])
D("+", "LIMITS", "large numbers", ["PRINT 999999+1", "PRINT 9999999+1", "PRINT 99999999+1", "PRINT 1E10+1", "PRINT 1E38+1E38"])
D("+", "LIMITS", "small numbers", ["PRINT .1+.2", "PRINT .000001+.000001", "PRINT 1E-10+1E-10", "PRINT -32768+-1", "PRINT -1E38+-1E38"])
D("+", "LIMITS", "string length", ["A$=" + S("X" * 60), "B$=A$+A$", "PRINT LEN(B$)", "C$=B$+B$", "PRINT LEN(C$)"])
P("+", "EFFECT", "in a program", ["10 A=1:B=2", "20 PRINT A+B", "30 A$=" + S("X"), "40 PRINT A$+A$"])
P("+", "ERRORS", "type mismatch in a program", ["10 PRINT 1+" + S("A"), "20 PRINT 2"])
# ---- comparison operators ----------------------------------------------------------------------------------------------------------------------------
for op in ("=", "<>", ">", "<", ">=", "<="):
    P(op, "PARAMETER_TYPES", "number against string", ["10 IF 1%s%s THEN PRINT %sT%s" % (op, S("A"), Q, Q), "20 PRINT %sEND%s" % (Q, Q)])
    P(op, "PARAMETER_TYPES", "string against number", ["10 IF %s%s1 THEN PRINT %sT%s" % (S("A"), op, Q, Q), "20 PRINT %sEND%s" % (Q, Q)])
    P(op, "SYNTAX", "missing right operand", ["10 IF 1%s THEN PRINT %sT%s" % (op, Q, Q), "20 PRINT %sEND%s" % (Q, Q)])
    P(op, "SYNTAX", "chained", ["10 IF 1%s2%s3 THEN PRINT %sT%s" % (op, op, Q, Q), "20 PRINT %sEND%s" % (Q, Q)])
    P(op, "LIMITS", "equal and nearly equal numbers", ["10 IF 1%s1 THEN PRINT %sA%s" % (op, Q, Q), "20 IF .1+.2%s.3 THEN PRINT %sB%s" % (op, Q, Q), "30 IF 32767%s32768 THEN PRINT %sC%s" % (op, Q, Q), "40 IF -1%s1 THEN PRINT %sD%s" % (op, Q, Q), "50 PRINT %sEND%s" % (Q, Q)])
    P(op, "EFFECT", "with expressions on both sides", ["10 A=2", "20 IF A+1%s2*A THEN PRINT %sT%s" % (op, Q, Q), "30 IF A*A%sA+A THEN PRINT %sU%s" % (op, Q, Q), "40 PRINT %sEND%s" % (Q, Q)])
    D(op, "EFFECT", "IF typed directly", ["IF 1%s2 THEN PRINT %sT%s" % (op, Q, Q), "IF 2%s1 THEN PRINT %sU%s" % (op, Q, Q), "PRINT %sEND%s" % (Q, Q)])
    P(op, "VARIABLE_TYPES", "integer and string variables", ["10 I%=5:A$=" + S("A") + ":B$=" + S("B"), "20 IF I%%%s5 THEN PRINT %sI%s" % (op, Q, Q), "30 IF A$%sB$ THEN PRINT %sS%s" % (op, Q, Q), "40 PRINT %sEND%s" % (Q, Q)])
# ---- CALL ----------------------------------------------------------------------------------------------------------------------------------------------
D("CALL", "SYNTAX", "no argument", ["CALL", "PRINT 1"])
D("CALL", "SYNTAX", "empty parentheses", ["CALL ()", "PRINT 1"])
D("CALL", "SYNTAX", "address without parentheses", ["CALL @C000", "PRINT 1"])
D("CALL", "SYNTAX", "open parenthesis only", ["CALL (@C000", "PRINT 1"])
D("CALL", "LIMITS", "address 0", ["CALL (0)", "PRINT 1"])
D("CALL", "LIMITS", "address -1", ["CALL (-1)", "PRINT 1"])
D("CALL", "LIMITS", "address 65536", ["CALL (65536)", "PRINT 1"])
D("CALL", "LIMITS", "address @FFFF", ["CALL (@FFFF)", "PRINT 1"])
D("CALL", "PARAMETER_TYPES", "string address", ["CALL (" + S("A") + ")", "PRINT 1"])
D("CALL", "PARAMETER_TYPES", "variable address", ["A=49152", "CALL (A)", "PRINT 1"])
D("CALL", "PARAMETER_TYPES", "decimal fraction address", ["CALL (49152.5)", "PRINT 1"])
D("CALL", "SYNTAX", "too many arguments", ["CALL (@C000,1,2,3,4,5)", "PRINT 1"])
D("CALL", "SYNTAX", "arguments without commas", ["CALL (@C000 1 2)", "PRINT 1"])
P("CALL", "EFFECT", "in a program", ["10 PRINT 1", "20 CALL (@C000)", "30 PRINT 2"])
# ---- DOS (bare machine: no DOS; box: DOS firmware) ----------------------------------------------------------------------------------------------------
D("DOS", "SYNTAX", "no argument, bare machine", ["DOS", "PRINT 1"])
D("DOS", "SYNTAX", "unknown word, bare machine", ["DOS FOO", "PRINT 1"])
D("DOS", "SYNTAX", "CAT, bare machine", ["DOS CAT", "PRINT 1"])
D("DOS", "SYNTAX", "no argument, box", ["DOS", "PRINT 1"], **BX)
D("DOS", "SYNTAX", "unknown word, box", ["DOS FOO", "PRINT 1"], **BX)
D("DOS", "SYNTAX", "comma after DOS, box", ["DOS,CAT", "PRINT 1"], **BX)
D("DOS", "PARAMETER_TYPES", "number after DOS, box", ["DOS 1", "PRINT 1"], **BX)
P("DOS", "EFFECT", "CAT in a program, box", ["10 DOS CAT", "20 PRINT 1"], **BX)
P("DOS", "EFFECT", "unknown word in a program, box", ["10 DOS FOO", "20 PRINT 1"], **BX)
# ---- FORMAT --------------------------------------------------------------------------------------------------------------------------------------------
for lo, hi in ((0, 3), (4, 7), (8, 11)):
    D("FORMAT", "LIMITS", "values %d-%d" % (lo, hi), sum([["FORMAT %d" % n, "PRINT 1/3"] for n in range(lo, hi + 1)], []))
D("FORMAT", "LIMITS", "values 12, 15, 16, 255", sum([["FORMAT %d" % n, "PRINT 1/3"] for n in (12, 15, 16, 255)], []))
D("FORMAT", "LIMITS", "values 256, 257, -1", sum([["FORMAT %d" % n, "PRINT 1/3"] for n in (256, 257, -1)], []))
D("FORMAT", "PARAMETER_TYPES", "string and fraction", ["FORMAT " + S("3"), "PRINT 1/3", "FORMAT 3.5", "PRINT 1/3"])
D("FORMAT", "PARAMETER_TYPES", "variable and expression", ["A=4", "FORMAT A", "PRINT 1/3", "FORMAT A-1", "PRINT 1/3"])
D("FORMAT", "SYNTAX", "parentheses and comma", ["FORMAT (3)", "PRINT 1/3", "FORMAT 3,4", "PRINT 1/3"])
D("FORMAT", "SYNTAX", "no argument", ["FORMAT", "PRINT 1/3"])
D("FORMAT", "EFFECT", "integers, strings and large numbers", ["FORMAT 3", "PRINT 12345", "PRINT 123456789", "PRINT 1E10", "PRINT " + S("ABCDEF"), "PRINT .5", "PRINT -2"])
P("FORMAT", "EFFECT", "in a program", ["10 FORMAT 4", "20 PRINT 22/7", "30 FORMAT 0", "40 PRINT 22/7"])
D("FORMAT", "EFFECT", "NEW and RUN keep the setting?", ["FORMAT 3", "NEW", "PRINT 1/3"])
# ---- MEM -----------------------------------------------------------------------------------------------------------------------------------------------
D("MEM", "SYNTAX", "alone", ["MEM", "PRINT 1"])
D("MEM", "SYNTAX", "with parentheses", ["PRINT MEM()", "PRINT MEM(1)", "PRINT 1"])
D("MEM", "SYNTAX", "assignment", ["MEM=1", "PRINT 1"])
D("MEM", "RETURN_TYPE", "in expressions", ["PRINT MEM+1", "PRINT MEM*2", "A=MEM:PRINT A", "PRINT MEM-MEM"])
D("MEM", "RETURN_TYPE", "as a string", ["A$=MEM", "PRINT 1", "PRINT STR$(MEM)"])
D("MEM", "EFFECT", "after DIM of different sizes", ["PRINT MEM", "DIM A(10)", "PRINT MEM", "DIM B(100)", "PRINT MEM", "DIM C$(10)", "PRINT MEM"])
D("MEM", "EFFECT", "after a program line and after NEW", ["PRINT MEM", "10 PRINT 1", "PRINT MEM", "NEW", "PRINT MEM"])
D("MEM", "LIMITS", "DIM that does not fit", ["DIM A(30000)", "PRINT MEM", "DIM B(5000)", "PRINT MEM"])
D("MEM", "EFFECT", "after string assignments", ["PRINT MEM", "A$=" + S("X" * 50), "PRINT MEM", "B$=A$", "PRINT MEM"])
P("MEM", "EFFECT", "in a program", ["10 PRINT MEM", "20 DIM A(10)", "30 PRINT MEM"])
D("MEM", "EFFECT", "box machine", ["PRINT MEM"], **BX)
# ---- POUT ----------------------------------------------------------------------------------------------------------------------------------------------
D("POUT", "SYNTAX", "alone, bare machine", ["POUT", "PRINT 1"])
D("POUT", "SYNTAX", "with a number, bare machine", ["POUT 1", "PRINT 1"])
D("POUT", "PARAMETER_TYPES", "with a string, bare machine", ["POUT " + S("A"), "PRINT 1"])
D("POUT", "SYNTAX", "alone, box", ["POUT", "PRINT 1"], **BX)
D("POUT", "SYNTAX", "with a number, box", ["POUT 1", "PRINT 1"], **BX)
D("POUT", "PARAMETER_TYPES", "with a string, box", ["POUT " + S("A"), "PRINT 1"], **BX)
P("POUT", "EFFECT", "in a program, bare machine", ["10 POUT", "20 PRINT 1"])
P("POUT", "EFFECT", "in a program, box", ["10 POUT", "20 PRINT 1"], **BX)
# ---- STR$ ----------------------------------------------------------------------------------------------------------------------------------------------
D("STR$", "SYNTAX", "no argument", ["PRINT STR$", "PRINT STR$()", "PRINT 1"])
D("STR$", "SYNTAX", "without parentheses", ["PRINT STR$ 5", "PRINT 1"])
D("STR$", "SYNTAX", "two arguments", ["PRINT STR$(1,2)", "PRINT 1"])
D("STR$", "PARAMETER_TYPES", "a string", ["PRINT STR$(" + S("A") + ")", "PRINT 1"])
D("STR$", "PARAMETER_TYPES", "variables", ["A=7:I%=8:A$=" + S("9"), "PRINT STR$(A)", "PRINT STR$(I%)", "PRINT STR$(A$)"])
D("STR$", "LIMITS", "integers around the limits", ["PRINT STR$(32767)", "PRINT STR$(32768)", "PRINT STR$(65535)", "PRINT STR$(65536)", "PRINT STR$(-32768)", "PRINT STR$(-32769)"])
D("STR$", "LIMITS", "large and small numbers", ["PRINT STR$(1E10)", "PRINT STR$(1E38)", "PRINT STR$(1E-10)", "PRINT STR$(.5)", "PRINT STR$(0)", "PRINT STR$(-.5)"])
D("STR$", "RETURN_TYPE", "length and concatenation", ["A$=STR$(123)", "PRINT A$+A$", "B$=STR$(5)+STR$(6)", "PRINT B$", "PRINT LEN(A$)"])
D("STR$", "RETURN_TYPE", "length of the result in an assignment", ["A$=STR$(-12)", "L=LEN(A$)", "PRINT L"])
P("STR$", "EFFECT", "in a program", ["10 A$=STR$(12)", "20 PRINT A$", "30 PRINT STR$(3)+STR$(4)"])
# ---- TOUT ----------------------------------------------------------------------------------------------------------------------------------------------
D("TOUT", "SYNTAX", "alone", ["TOUT", "PRINT 1"])
D("TOUT", "SYNTAX", "with a number", ["TOUT 1", "PRINT 1"])
D("TOUT", "SYNTAX", "with parentheses", ["TOUT (1)", "PRINT 1"])
D("TOUT", "PARAMETER_TYPES", "with a string", ["TOUT " + S("A"), "PRINT 1"])
D("TOUT", "SYNTAX", "two arguments", ["TOUT 1,2", "PRINT 1"])
P("TOUT", "EFFECT", "in a program", ["10 TOUT", "20 PRINT 1"])
# ---- USR -----------------------------------------------------------------------------------------------------------------------------------------------
D("USR", "SYNTAX", "no argument", ["PRINT USR", "PRINT USR()", "PRINT 1"])
D("USR", "SYNTAX", "without parentheses", ["PRINT USR @C000", "PRINT 1"])
D("USR", "SYNTAX", "two arguments", ["PRINT USR(@C000,1)", "PRINT 1"])
D("USR", "PARAMETER_TYPES", "a string", ["PRINT USR(" + S("A") + ")", "PRINT 1"])
D("USR", "LIMITS", "address 0", ["PRINT USR(0)", "PRINT 1"])
D("USR", "LIMITS", "address -1", ["PRINT USR(-1)", "PRINT 1"])
D("USR", "LIMITS", "address 65536", ["PRINT USR(65536)", "PRINT 1"])
D("USR", "LIMITS", "address @FFFF", ["PRINT USR(@FFFF)", "PRINT 1"])
D("USR", "PARAMETER_TYPES", "variable address", ["A=49152", "PRINT USR(A)", "PRINT 1"])
P("USR", "EFFECT", "in a program", ["10 PRINT 1", "20 A=USR(@C000)", "30 PRINT 2"])


# ---- rerun cases (2026-12-27): one setting per case so that nothing scrolls off; string-only variable programs ----------------------------------------
for _n in (0, 4, 8, 12):
    D("FORMAT", "LIMITS", "rerun: FORMAT %d alone" % _n, ["FORMAT %d" % _n, "PRINT 1/3"])
D("FORMAT", "EFFECT", "rerun: FORMAT 3 and a 5-digit number", ["FORMAT 3", "PRINT 12345"])
for _op in ("=", "<>", ">", "<", ">=", "<="):
    P(_op, "VARIABLE_TYPES", "rerun: string variables only", ['10 A$="A":B$="B"', '20 IF A$%sB$ THEN PRINT "S"' % _op, '30 PRINT "END"'])
P("=", "VARIABLE_TYPES", "rerun: integer variable alone", ["10 I%=5", '20 IF I%=5 THEN PRINT "I"', '30 PRINT "END"'])
D("=", "VARIABLE_TYPES", "rerun: integer variable in direct mode", ["I%=3", "PRINT I%"])


def main():
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not c["id"].startswith("XH")]
    print("%d cases" % len(CASES))
    if "--dry" in sys.argv:
        return 0
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + CASES, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
