"""Appends the block B14-closing to tests/comx35/tests.json: the items of COMX35_BASIC_V100 that the earlier blocks (B08-B13) left uncovered in the coverage
report (errors E57/E19/E33/E62/E64, features of FOR/GOSUB/strings, no_errors candidates, name rules of the variable kinds, parameter kinds).
Ids start with XC and are replaced at every run; nothing else in tests.json is touched.

  python tools/testsuite/gen_comx35_closing_cases.py          (writes tests.json)
  python tools/testsuite/gen_comx35_closing_cases.py --dry

Every case: no printer, one key line per entry, the screen is the result (screenshot). The cases of one group follow each other on the screen
(an error prints ERR CODE n and the next line goes on). RENUMBER E63 (not enough memory) is NOT tried: it needs a program that fills the memory.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
REPORT = os.path.join(ROOT, "tests", "coverage", "COMX35_BASIC_V100.json")
BLOCK = "B14-closing"
NAMES = os.path.join(ROOT, "tests", "comx35", "names.json")

P = lambda *lines: ["NEW"] + list(lines) + ["RUN"]          # a program typed line by line and run
# (title, keys, wait_s, covers, why)
CASES = [
    # errors
    ("INPUT A with a text answer, answer typed", P("10 INPUT A", "20 PRINT A") + ["XYZ"], 15, ["error:0:INPUT:E19"], "The same with the answer XYZ typed."),
    ("INPUT with no variable", P("10 INPUT"), 15, [], "A syntax error of INPUT without a variable."),
    ("INPUT A$ with an empty answer", P("10 INPUT A$", "20 PRINT LEN(A$)") + [""], 15, ["error:0:INPUT:E33"], "An empty answer to a string INPUT (E33 is recorded as `No such string found in the INPUT statement`)."),
    ("READ a text into a number", P("10 DATA ABC", "20 READ A", "30 PRINT A"), 15, ["error:0:READ:E19"], "READ of a text datum into a numeric variable (E19 is recorded as `Syntax error in READ`)."),
    ("READ with no DATA", P("10 READ A", "20 PRINT A"), 15, [], "READ without any DATA line."),
    ("RENUMBER with a missing target", ["NEW", "10 GOTO 999", "20 END", "RENUMBER", "LIST"], 15, ["error:0:RENUMBER:E64"], "GOTO 999 with no line 999, then RENUMBER (E64 is recorded as `located a line number error`)."),
    ("DOS without the DOS card", ["DOS"], 15, ["error:0:DOS:E62"], "DOS on the box without a DOS ROM card (E62 is recorded as `ROM or ROM card not present`)."),
    ("POUT without a printer card", ["POUT"], 15, ["error:0:POUT:E62"], "POUT with no printer ROM (E62)."),
    # features
    ("FOR: the loop variable is changed", P("10 FOR I=1 TO 6", "20 PRINT I", "30 I=I+1", "40 NEXT I"), 15, ["feature:FOR_VARIABLE_CHANGEABLE"], "If the variable can be changed in the loop the output is 1 3 5; otherwise 1 2 3 4 5 6."),
    ("FOR: the limit is changed", P("10 N=3", "20 FOR I=1 TO N", "30 N=10", "40 PRINT I", "50 NEXT I"), 15, ["feature:FOR_LIMIT_EVALUATED"], "1 2 3 if the limit is evaluated once, 1..10 if at every NEXT."),
    ("FOR: NEXT of the outer loop first", P("10 FOR I=1 TO 2", "20 FOR J=1 TO 2", "30 NEXT I", '40 PRINT "X"', "50 NEXT J", "60 NEXT I"), 15, ["feature:FOR_NESTING_CHECK"], "NEXT I while J is the innermost open loop."),
    ("FOR: the same variable twice", P("10 FOR I=1 TO 2", "20 FOR I=1 TO 2", "30 PRINT I", "40 NEXT I", "50 NEXT I"), 15, ["feature:FOR_REENTRY"], "FOR on a variable that already is a loop variable."),
    ("GOSUB: nested calls", P("10 GOSUB 100", '20 PRINT "END"', "30 END", '100 PRINT "A"', "110 GOSUB 200", "120 RETURN", '200 PRINT "B"', "210 RETURN"), 15, ["feature:GOSUB_NESTING"], "A, B, END if nested calls work."),
    ("GOSUB: a subroutine calls itself", P("10 N=0", "20 GOSUB 100", "30 PRINT N", "40 END", "100 N=N+1", "110 IF N<5 THEN GOSUB 100", "120 RETURN"), 30, ["feature:GOSUB_RECURSION"], "5 if the recursion works."),
    ("String with a carriage return inside", ['A$="AB"+CHR$(13)+"CD"', "PRINT LEN(A$)", "PRINT A$"], 15, ["feature:STRING_TERMINATOR"], "Code 13 is the terminator of a stored string (recorded): the length shows whether the part after CHR$(13) is kept."),
    ("MEM before and after a string", ["PRINT MEM", 'A$="HELLO"', "PRINT MEM", 'B$="HELLO WORLD"', "PRINT MEM"], 15, ["feature:STRING_STORAGE"], "How much memory a string takes: record of 5 + 3 bytes? (recorded: letter, index, length + 1, characters, carriage return)."),
    ("TAB and the comma zones", ['PRINT TAB(5);"A"', 'PRINT TAB(12);"B"', 'PRINT "A","B","C"'], 15, ["feature:VARIABLE_TAB_STOPS"], "TAB moves to any column; the comma zones are fixed."),
    ("Keywords typed letter by letter", ["PRINT 1+1"], 15, ["feature:MODAL_KEYBOARD"], "A keyword typed with its letters is accepted: no keyword mode."),
    # no_errors candidates: try to make them fail
    ("CALL without argument", ["CALL"], 15, ["no_errors:CALL:candidate"], "CALL with nothing after it."),
    ("CALL with a text", ['CALL "A"'], 15, ["no_errors:CALL:candidate"], "CALL with a string."),
    ("USR without argument", ["PRINT USR"], 15, ["no_errors:USR:candidate"], "USR with no argument."),
    ("USR with a text", ['PRINT USR("A")'], 15, ["no_errors:USR:candidate"], "USR with a string."),
    ("TOUT without argument", ["TOUT"], 15, ["no_errors:TOUT:candidate"], "TOUT with nothing after it."),
    ("TOUT with a text", ['TOUT "A"'], 15, ["no_errors:TOUT:candidate"], "TOUT with a string."),
    ("REM with odd characters", P('10 REM "\':;,()+-*/^<>= GOTO 5 THEN', "20 PRINT 1", "30 REM"), 15, ["no_errors:REM:marked"], "REM followed by quotes, separators and keywords, and an empty REM: RUN must print 1."),
]
# PSAVE/DSAVE write a tape file: the XML has the cassette element with a file name (cassette=True)
TAPE = [
    ("PSAVE of an empty program", ["NEW", "PSAVE"], 40, ["no_errors:PSAVE:candidate"], "PSAVE with no program."),
    ("PSAVE with an argument", ["10 PRINT 1", "PSAVE 1"], 40, ["no_errors:PSAVE:candidate"], "PSAVE followed by a number."),
    ("DSAVE with no variables", ["NEW", "DSAVE"], 40, ["no_errors:DSAVE:candidate"], "DSAVE with nothing defined."),
    ("DSAVE with an argument", ["A=1", "DSAVE 1"], 40, ["no_errors:DSAVE:candidate"], "DSAVE followed by a number."),
]
# names rules and indexes of the variable kinds; parameter kinds
VARS = [
    ("Float array names", ["DIM A(2)", "A(1)=7", "PRINT A(1)", "DIM AB(2)", "DIM 1A(2)", "DIM A1(2)"], 15, ["variable:FLOAT_ARRAY:name"], "A one-letter array name works; two letters, a digit first, a letter and a digit?"),
    ("Integer variable names", ["DEFINT Z", "A=5.7", "PRINT A", "AB=1", "1A=1"], 15, ["variable:INTEGER_VARIABLE:name"], "After DEFINT Z the letters A..Z are integers; two letters or a digit first are refused?"),
    ("Integer array names and indexes", ["DEFINT Z", "DIM A(2,2)", "A(1,1)=7", "A(2,2)=9", "PRINT A(1,1),A(2,2)", "A(3,1)=1", "A(1,3)=1", "A(0,1)=1", "DIM AB(2)"], 15,
     ["variable:INTEGER_ARRAY:name", "variable:INTEGER_ARRAY:index"], "Two dimensions, first and last index accepted, one outside refused; a two-letter name."),
    ("String array names", ["DIM A$(2)", 'A$(1)="X"', "PRINT A$(1)", "DIM AB$(2)", "DIM 1$(2)"], 15, ["variable:STRING_ARRAY:name"], "A one-letter string array name works; two letters or a digit first?"),
    ("ANY_EXPR in PRINT and DATA", ["PRINT 1+1", 'PRINT "A"+"B"', "PRINT 5>3", "NEW", "10 DATA 1+1", "20 READ A", "30 PRINT A", "RUN"], 15, ["parameter:ANY_EXPR:accepts"], "An expression in PRINT (number, text, relation) and in DATA."),
    ("FREE_TEXT in REM and INPUT", ["NEW", '10 REM ANY TEXT, 1+1 "Q"', '20 INPUT "TEXT, 1+1" A$', "30 PRINT A$", "RUN", "OK"], 15, ["parameter:FREE_TEXT:accepts"], "Free text after REM and as the prompt of INPUT."),
    ("NUM_ARRAY_NAME in DIM", ["DIM A(3)", "DIM 5(3)", "DIM A", "DIM A(1+1)", "DIM A$(2)"], 15, ["parameter:NUM_ARRAY_NAME:accepts"], "A numeric array name in DIM, a digit, no parentheses, an expression as size."),
    ("NUM_VAR in LET, FOR, DEFINT, READ", ["LET A=1", "LET 5=1", 'LET A=""', "FOR 5=1 TO 2", "DEFINT 5", "NEW", "10 DATA 3", "20 READ B", "30 PRINT B", "RUN"], 15, ["parameter:NUM_VAR:accepts"], "A numeric variable where one is expected, and a literal or text in its place."),
    ("STATEMENT after THEN", ["IF 1=1 THEN PRINT 1", "IF 1=0 THEN PRINT 2", "NEW", "10 IF 1=1 THEN GOTO 30", "20 PRINT 3", "30 PRINT 4", "RUN", "IF 1=1 THEN"], 15, ["parameter:STATEMENT:accepts"], "A statement after THEN, a GOTO, and a THEN with nothing after it."),
    ("STR_VAR in LET, LEN, MID$, READ", ['A$="XYZ"', "PRINT LEN(A$)", "PRINT MID$(A$,2,1)", "PRINT LEN(5)", "PRINT MID$(5,1,1)", "A$=5", "NEW", '10 DATA "X"', "20 READ B$", "30 PRINT B$", "RUN"], 15, ["parameter:STR_VAR:accepts"], "A string variable where one is expected, and a number in its place."),
]


def main():
    dry = "--dry" in sys.argv
    known = {i["key"] for i in json.load(open(REPORT, encoding="utf-8"))["items"]}
    cases, missing = [], set()

    def add(title, keys, wait, cover, why, **kw):
        for k in cover:
            if k not in known:
                missing.add(k)
        cases.append({"id": "XC%d %s" % (len(cases) + 1, title), "machines": ["box"], "block": BLOCK, "title": title,
                      "description": why + " [observation: screenshot; no printer]", "raw_keys": keys, "no_printer": True, "wait_s": wait,
                      "screen_only": True, "covers": [k for k in cover if k in known], **kw})

    for c in CASES + VARS:
        add(*c)
    for c in TAPE:
        add(*c, cassette=True)
    names = json.load(open(NAMES, encoding="utf-8"))["cases"] if os.path.exists(NAMES) else {}
    # E57: a tape of the other kind. C241 holds a PSAVE tape, C244 a DSAVE tape (written earlier; do not run them again before these two cases)
    add("DLOAD of a program tape", ["DLOAD"], 40, ["error:0:DLOAD:E57"], "C241 saved a program with PSAVE: DLOAD of it (E57 is recorded as `The file is not a BASIC program`; the tape holds a program).", cassette_dir="C241")
    add("PLOAD of a data tape", ["PLOAD"], 40, ["error:0:PLOAD:E57"], "C244 saved data with DSAVE: PLOAD of it (E57).", cassette_dir="C244")
    # added after the first export: new cases go at the end so that the ids XC and the file ids of the earlier ones do not move
    for c in (
        ("NEW with an argument", ["NEW 1"], 15, ["error:0:NEW:E42"], "The error of an argument after the statement (as for CLS 1)."),
        ("LET above the float limit", ["A=1.8E38"], 15, ["error:0:LET:E15"], "A float above 1.7E38 in LET."),
        ("LET with a three-digit hexadecimal constant", ["LET C=@1F3"], 15, ["error:0:LET:E27"], "`@` needs four hex digits."),
        ("IF on a string that is not set", ['IF Z$="A" THEN PRINT 1'], 15, ["error:0:IF...THEN:E54"], "The condition names a string variable never set."),
    ):
        add(*c)
    # reruns after the run of 18/12/2026 (screen cut at the top, keys typed too late, tapes that need more than 40 s)
    for c in (
        ("rerun: DEFINT Z, A=5.7", ["DEFINT Z", "A=5.7", "PRINT A"], 20, [], "Does an integer variable round or truncate 5.7?"),
        ("rerun: integer variable names", ["DEFINT Z", "AB=1", "1A=1"], 20, [], "Two letters, a digit first, with DEFINT Z."),
        ("rerun: integer array, two dimensions", ["DEFINT Z", "DIM A(2,2)", "A(1,1)=7", "A(2,2)=9", "PRINT A(1,1),A(2,2)"], 20, [], "First and last index of two dimensions."),
        ("rerun: integer array, outside the indexes", ["DEFINT Z", "DIM A(2,2)", "A(3,1)=1", "A(1,3)=1", "A(0,1)=1"], 20, [], "One outside in each dimension and the index 0."),
        ("rerun: integer array, two-letter name", ["DEFINT Z", "DIM AB(2)"], 20, [], "A two-letter array name with DEFINT Z."),
        ("rerun: DIM with a digit first", ["DIM 1A(2)"], 20, [], "Alone on a fresh machine (it gave ERR CODE 3 after DIM A(2))."),
        ("rerun: DIM with a digit as the name", ["DIM 5(3)"], 20, [], "Alone on a fresh machine (it gave ERR CODE 3 after DIM A(3))."),
        ("rerun: DIM with an expression as the size", ["DIM A(1+1)", "A(2)=5", "PRINT A(2)"], 20, [], "An expression between the parentheses."),
        ("rerun: NUM_VAR in LET", ["LET A=1", "LET 5=1", 'LET A=""'], 20, [], "A numeric variable, a number and a text where the variable goes."),
        ("rerun: STR_VAR in LET, LEN, MID$", ['A$="XYZ"', "PRINT LEN(A$)", 'PRINT MID$(A$,2,1)'], 20, [], "A string variable where one is expected."),
    ):
        add(*c)
    for c in (
        ("rerun: PSAVE of an empty program", ["NEW", "PSAVE"], 90, [], "Waits 90 s (the tape takes about 30 s)."),
        ("rerun: DSAVE with no variables", ["NEW", "DSAVE"], 90, [], "Waits 90 s."),
    ):
        add(*c, cassette=True)
    add("rerun: DLOAD of a program tape", ["DLOAD"], 90, [], "Tape of C241 (PSAVE), 90 s.", cassette_dir="C241")
    add("rerun: PLOAD of a data tape", ["PLOAD"], 90, [], "Tape of C244 (DSAVE), 90 s.", cassette_dir="C244")
    print("%d cases; keys not in the report: %s" % (len(cases), sorted(missing)))
    if dry:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not c["id"].startswith("XC")]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + cases, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    print("-> %s (%d cases)" % (PATH, len(keep) + len(cases)))


if __name__ == "__main__":
    sys.exit(main())
