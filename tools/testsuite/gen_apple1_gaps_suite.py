"""Whole gap-closing suite of the chat Apple I (message 2026-12-31-1610, D-0547) as observation cases in tests/apple1/tests.json.

Areas: 1 INFERRED examples without an expected result (gen_apple1_gaps_cases.py) and COLOR in D; 2 errors (one case per row of
entry_error, the codes per version, the entries without errors at their worst arguments, the generic errors); 3 features;
4 tables (display codes, keywords and tokens, memory pointers, variable and program layout, WozMon commands, keyboard and display
ports); 5 procedures. All cases are observations ("observe": true, no expected screen); the cases that can leave BASIC, change
HIMEM or LOMEM, loop for ever or write to the display port are alone in their file ("reinit": true). A case on a version that lacks
the statement answers with an error message, which is an observation too. Ids: GCOL*, GX* (area 1), G2*, G3*, G4*, G5*.
Not scriptable through the Terminal Card, left out and listed in tests/PROCEDURE.md: CTRL+C (STOPPED AT n), lower case input (the
card forces upper case), tape LOAD and SAVE (the cassette transport of POM1 is a GUI widget), the RAM variants (no strict flag).
Idempotent: the cases whose source starts with "gaps:" are rebuilt on every run. Usage: python tools/testsuite/gen_apple1_gaps_suite.py
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import gen_apple1_gaps_cases as g1

ALL = ["C", "D", "H", "N"]
cases = []


def add(cid, lines, src, machines=None, reinit=False):
    cid = cid.replace("_", "")      # the marker line of the transcript reader allows letters and digits only
    c = {"id": cid, "machines": machines or ALL, "lines": list(lines), "observe": True, "source": "gaps: " + src}
    if reinit:
        c["reinit"] = True
    cases.append(c)


TAIL = ["PRINT 7", "LIST"]            # state afterwards: the prompt is back, the program is still there

# ------------------------------------------------------------------ area 2: errors
def area2():
    P = "area 2 "
    # LIST, RUN, DEL, AUTO, LOMEM=
    add("G201", ["10 PRINT 1", "10 LIST", "LIST", "RUN"], P + "LIST typed in a program line (entry_error 87)")
    add("G202", ["10 PRINT 1", "LIST -1"] + TAIL, P + "LIST -1 (88)")
    add("G203", ["10 PRINT 1", "RUN 99"] + TAIL, P + "RUN of a line that does not exist (89)")
    add("G204", ["10 PRINT 1", "RUN -1"] + TAIL, P + "RUN -1 (90)")
    add("G205", ["10 PRINT 1", "DEL -1"] + TAIL, P + "DEL -1 (91)")
    add("G206", ["10 PRINT 1", "AUTO -1"] + TAIL, P + "AUTO -1 (92)", reinit=True)
    add("G207", ["10 PRINT 1", "LOMEM=-1"] + TAIL, P + "LOMEM=-1 (93)", reinit=True)
    add("G208", ["10 PRINT 1", "LOMEM=32767"] + TAIL, P + "LOMEM above HIMEM (93)", reinit=True)
    add("G209", ["10 PRINT 1", "LOMEM=HIMEM"] + TAIL, P + "LOMEM=HIMEM, equal fails too (93)", reinit=True)
    # strings
    add("G210", ["DIM A$(3)", 'A$="ABCDEF"', "PRINT A$"] + TAIL, P + "string longer than the destination (94)")
    add("G211", ["DIM A$(5)", 'A$="HELLO"', 'A$(7,8)="X"', "PRINT A$"] + TAIL, P + "substring start beyond length+1 (95)")
    add("G212", ["DIM A$(5)", 'A$="HELLO"', 'A$(0)="X"', "PRINT A$"] + TAIL, P + "substring start 0 (95)")
    add("G213", ["DIM A$(5)", 'A$="HELLO"', 'A$(6)="X"', "PRINT A$"] + TAIL, P + "substring at length+1 beyond the maximum (96)")
    add("G214", ["DIM A$(5)", 'A$="HEL"', 'A$(4,9)="ABCDEF"', "PRINT A$"] + TAIL, P + "substring characters do not fit (96)")
    add("G215", ["DIM A$(5)", 'A$="HELLO"', "PRINT A$(2,9)", "PRINT A$(0,2)", "PRINT A$(3,2)"] + TAIL, P + "substring read out of range (rule 32)")
    # branches
    add("G216", ["10 IF 1=1 THEN 99", "RUN"] + TAIL, P + "IF...THEN to a missing line (97)")
    add("G217", ["10 GOTO 99", "RUN"] + TAIL, P + "GOTO a missing line (98)")
    add("G218", ["10 GOSUB 99", "RUN"] + TAIL, P + "GOSUB a missing line (106)")
    add("G219", ["GOTO 99"] + TAIL, P + "GOTO in direct mode, missing line")
    # DIM
    add("G220", ["DIM A(5)", "DIM A(5)", "PRINT 1"] + TAIL, P + "DIM of a variable that exists (99)")
    add("G221", ["DIM A(5)", "DIM B(5)", "DIM A(5)", "PRINT 1"] + TAIL, P + "DIM of an existing array that is not the last (99)")
    add("G222", ["DIM D(2000)", "PRINT 1"] + TAIL, P + "DIM D(2000), MEM FULL (100)")
    add("G223", ["DIM A(0)"] + TAIL, P + "DIM A(0) (101)")
    add("G224", ["DIM A(-1)"] + TAIL, P + "DIM A(-1) (101)")
    add("G225", ["DIM A(32767)"] + TAIL, P + "DIM A(32767) (101)", reinit=True)
    add("G226", ["DIM A$(0)"] + TAIL, P + "string of size 0 (102)")
    add("G227", ["DIM A$(255)", "PRINT 1"] + TAIL, P + "string of size 255 (103)")
    add("G228", ["DIM A$(256)", "PRINT 1"] + TAIL, P + "string of size 256 (103)")
    add("G229", ["DIM A$(257)", "PRINT 1"] + TAIL, P + "string of size 257 (103)")
    # FOR, NEXT, GOSUB, RETURN
    for n in (8, 9):
        ls = ["%d FOR I%d=1 TO 1" % (10 * (k + 1), k) for k in range(n)] + ["%d PRINT %d" % (10 * (n + 1), n)]
        ls += ["%d NEXT I%d" % (10 * (n + 2 + k), n - 1 - k) for k in range(n)] + ["RUN"]
        add("G23%d" % (n - 8), ls + TAIL, P + "%d nested FORs (104)" % n)
    ls = ["10 FOR I=1 TO 2", "20 FOR I=1 TO 2", "30 PRINT I", "40 NEXT I", "50 NEXT I", "RUN"]
    add("G232", ls + TAIL, P + "FOR on a variable whose loop is open (104)")
    add("G233", ["10 NEXT I", "RUN"] + TAIL, P + "NEXT without FOR (105)")
    add("G234", ["10 FOR I=1 TO 2", "20 NEXT I", "30 NEXT I", "RUN"] + TAIL, P + "NEXT of a finished loop (105)")
    add("G235", ["10 FOR I=1 TO 2", "20 FOR J=1 TO 2", "30 NEXT I", "40 NEXT J", "RUN"] + TAIL, P + "NEXT of the outer loop first (105)")
    add("G236", ["10 GOSUB 10", "20 END", "RUN"] + TAIL, P + "GOSUB recursion without end (107)", reinit=True)
    add("G237", ["10 FOR I=1 TO 9", "20 GOSUB 100", "30 NEXT I", "40 END", "100 PRINT I", "110 IF I<9 THEN GOSUB 100", "120 RETURN", "RUN"] + TAIL,
        P + "ninth GOSUB active (107)", reinit=True)
    add("G238", ["10 RETURN", "RUN"] + TAIL, P + "RETURN without GOSUB (108)")
    # INPUT, END, arithmetic
    add("G239", ["10 INPUT A", "20 PRINT A", "30 END", "RUN", "XYZ", "5"] + TAIL, P + "INPUT, bad data then good (109, 129)")
    add("G240", ["10 INPUT A$", "20 PRINT A$", "30 END", "RUN", "XYZ"] + TAIL, P + "INPUT of a string without DIM")
    add("G241", ["10 PRINT 1", "RUN"] + TAIL, P + "program without END (110)")
    add("G242", ["PRINT RND(0)", "PRINT RND(-1)", "PRINT RND(1)"] + TAIL, P + "RND(0) (111)")
    add("G243", ["PRINT 1/0", "PRINT 5 MOD 0", "PRINT 0/0"] + TAIL, P + "division by zero and MOD 0 (112, 113)")
    add("G244", ["PRINT 32767+1", "PRINT -32767-2", "PRINT 200*200", "PRINT 32767*2"] + TAIL, P + "overflow of arithmetic (rule 28)")
    add("G245", ["PRINT 32768", "PRINT -32768", "PRINT 99999"] + TAIL, P + "constants above 32767 (rule 29)")
    add("G246", ["DIM A(5)", "PRINT A(0)", "PRINT A(6)", "PRINT A(-1)", "PRINT A(5)"] + TAIL, P + "array subscripts out of range (rule 31)")
    add("G247", ["A(1)=5", "PRINT A(1)"] + TAIL, P + "array used without DIM (rule 31)")
    # parentheses: 13, 14, 17, 18, 19, 20 levels in PRINT
    for n in (13, 14, 17, 18, 19, 20):
        add("G248_%d" % n, ["PRINT " + "(" * n + "1" + ")" * n] + TAIL, P + "%d nested parentheses (114)" % n)
    # graphics and POKE
    for k, (v, s) in enumerate([("256", "COLOR=256"), ("-1", "COLOR=-1"), ("255", "COLOR=255"), ("0", "COLOR=0")]):
        add("G249_%d" % k, [s] + TAIL, P + s + " (115)")
    for k, s in enumerate(["PLOT 256,0", "PLOT 0,256", "PLOT -1,0", "PLOT 0,-1", "PLOT 0,47", "PLOT 0,48", "PLOT 39,0", "PLOT 40,0", "PLOT 50,10",
                           "PLOT 255,255"]):
        add("G250_%d" % k, [s] + TAIL, P + s + " (116-119)")
    for k, s in enumerate(["HLIN 256,1 AT 0", "HLIN 0,256 AT 0", "HLIN 0,1 AT 256", "HLIN 0,1 AT 47", "HLIN 0,1 AT 48", "HLIN 1,5 AT 5", "HLIN 5,1 AT 5",
                           "HLIN 0,39 AT 0", "HLIN 0,40 AT 0"]):
        add("G251_%d" % k, [s] + TAIL, P + s + " (120-123, 130, 131)")
    for k, s in enumerate(["VLIN 256,1 AT 0", "VLIN 0,256 AT 0", "VLIN 0,1 AT 256", "VLIN 0,1 AT 47", "VLIN 0,1 AT 48", "VLIN 1,5 AT 5", "VLIN 5,1 AT 5",
                           "VLIN 0,47 AT 0", "VLIN 0,48 AT 0"]):
        add("G252_%d" % k, [s] + TAIL, P + s + " (124-127)")
    for k, s in enumerate(["POKE 4,256", "POKE 4,-1", "POKE 4,255", "POKE 4,0"]):
        add("G253_%d" % k, [s, "PRINT PEEK(4)"] + TAIL, P + s + " (128)")
    # direct-mode-only statements and removed words (133-139)
    add("G254", ["10 SCR", "SCR 1", "SCR"] + TAIL, P + "SCR followed by anything, SCR in a program line (133)")
    add("G255", ["10 CLR", "CLR 1", "CLR"] + TAIL, P + "CLR followed by anything, CLR in a program line (134)")
    add("G256", ['DIM A$(5)', 'A$="ABC"', "PRINT LEN(A$)", "PRINT LEN(5)", "PRINT LEN A$", "PRINT LEN(A$"] + TAIL, P + "LEN with a bad argument (135)")
    add("G257", ["10 OFF", "RUN"] + TAIL, P + "OFF in a program line (136, 139)", reinit=True)
    add("G258", ["INPX", "10 INPX A", "PRINT 1"] + TAIL, P + "INPX (137)")
    add("G259", ["PRINT RNDX(5)", "10 A=RNDX(5)", "PRINT 1"] + TAIL, P + "RNDX (138)")
    # entries without errors at their worst arguments (no_errors = 1): REM, HIMEM, LOMEM, COLOR
    add("G260", ["10 REM " + "X" * 100, "20 REM " + "X" * 120, "30 REM " + "X" * 140, "40 REM " + "X" * 200, "50 PRINT 1", "RUN"] + TAIL, P + "REM with long texts")
    add("G261", ["10 REM", "20 REM 1/0", "30 REM \"", "40 REM THEN ELSE", "50 PRINT 1", "RUN"] + TAIL, P + "REM with odd texts")
    for k, s in enumerate(["HIMEM=0", "HIMEM=-1", "HIMEM=32767", "HIMEM=32768", "HIMEM=65535", "HIMEM=1", "HIMEM=100"]):
        add("G262_%d" % k, ["PRINT 1", s, "PRINT 2"], P + s, reinit=True)
    for k, s in enumerate(["LOMEM=0", "LOMEM=1", "LOMEM=100", "LOMEM=4095"]):
        add("G263_%d" % k, ["PRINT 1", s, "PRINT 2"], P + s, reinit=True)
    add("G264", ["PRINT COLOR", "PRINT COLOR+1", "COLOR=COLOR", "PRINT COLOR"], P + "COLOR function")
    # generic errors: MEM FULL by a long program; RETYPE LINE; TOO LONG (line too long for the buffer)
    add("G265", ["%d PRINT %d" % (10 + 10 * k, 10000 + k) for k in range(300)] + ["RUN"] + TAIL, P + "300 program lines, MEM FULL", reinit=True)
    add("G266", ["10 PRINT \"" + "A" * 120 + "\"", "20 PRINT \"" + "A" * 140 + "\"", "30 PRINT 1", "RUN"] + TAIL, P + "lines of 127-ish characters (TOO LONG)")
    add("G267", ["PRINT " + "1+" * 70 + "1"] + TAIL, P + "a long expression, TOO LONG")
    add("G268", ["PRINT", "PRINT ;", "PRINT ,", "PRINT 1;;2", "PRINT )", "PRINT (", "10", "LIST", "  ", "PRINT \"A", "PRINT \"A\"\""] + TAIL, P + "syntax errors of PRINT")
    add("G269", ["FOR", "NEXT", "IF", "THEN", "GOTO", "GOSUB", "DIM", "INPUT", "LET", "END", "RETURN", "REM", "STEP", "TO", "AT"] + TAIL, P + "every statement keyword alone")


# ------------------------------------------------------------------ area 3: features
def area3():
    P = "area 3 "
    add("G301", ["0 PRINT 1", "32767 PRINT 2", "LIST", "RUN"], P + "LINE_NUMBERS 0 and 32767")
    add("G302", ["32768 PRINT 3", "65535 PRINT 4", "-1 PRINT 5", "LIST"], P + "LINE_NUMBERS above 32767")
    add("G303", ["10 PRINT 1", "10", "LIST", "20", "LIST"], P + "a line number alone deletes the line")
    add("G304", ["PRINT 1: PRINT 2", "10 PRINT 1: PRINT 2", "RUN", "LIST"], P + "statements separated by a colon")
    for k, n in enumerate((5, 10, 20, 39, 40, 41, 80, 255, 256, 0)):
        add("G305_%d" % k, ["TAB %d: PRINT \"X\"" % n, "PRINT 1"], P + "VARIABLE_TAB_STOPS TAB %d" % n)
    add("G306", ["A=5", "TAB A: PRINT \"X\"", "TAB A*2: PRINT \"Y\"", "TAB 5: PRINT 1; TAB 10: PRINT 2"] + TAIL, P + "TAB with an expression")
    add("G307", ["PRINT 1,2,3", "PRINT 1;2;3", "PRINT \"A\",\"B\"", "PRINT 1,"] + TAIL, P + "comma and semicolon in PRINT (tab stops)")
    for k, n in enumerate((100, 126, 127, 128, 129, 150, 200, 255)):
        pre = "10 PRINT \""
        add("G308_%d" % k, [pre + "X" * (n - len(pre) - 1) + "\"", "LIST", "RUN"], P + "LINE_MAX_CHARS line of %d characters" % n)
    for k, n in enumerate((126, 127, 128, 160)):
        add("G309_%d" % k, ["10 REM " + "Y" * (n - 7), "20 PRINT 1", "LIST", "RUN"], P + "LINE_MAX_CHARS REM of %d characters" % n)
    add("G310", ["PRINT 5/2", "PRINT 2.5", "A=1.5", "PRINT A", "PRINT 7/2*2", "PRINT 1E3", "PRINT .5"] + TAIL, P + "MIXED_NUMERIC_MODES, integers only")
    add("G311", ["PRINT 1<2<3", "PRINT 3>2>1", "IF 1<2<3 THEN PRINT \"Y\"", "IF 1<2 AND 2<3 THEN PRINT \"Z\"", "IF 3>2>1 THEN PRINT \"W\""] + TAIL,
        P + "RELATIONAL_COMPOUND")
    for k, s in enumerate(["1=<2", "1=>0", "1<>2", "1#2", "1><2", "2>=1", "2<=3", "2==2", "1=2", "(1<2)+(2<3)", "(1<2)*5"]):
        add("G312_%d" % k, ["IF %s THEN PRINT \"YES\"" % s, "PRINT 7"], P + "RELATIONAL_REVERSED %s" % s)
    add("G313", ["L=3", "10 FOR I=1 TO L", "20 L=1", "30 PRINT I", "40 NEXT I", "RUN"] + TAIL, P + "FOR_LIMIT_EVALUATED limit changed in the loop")
    add("G314", ["10 FOR I=1 TO 3", "20 I=I+1", "30 PRINT I", "40 NEXT I", "RUN"] + TAIL, P + "loop variable changed inside the loop")
    add("G315", ["10 S=2", "20 FOR I=1 TO 7 STEP S", "30 S=1", "40 PRINT I", "50 NEXT I", "RUN"] + TAIL, P + "STEP changed inside the loop")
    add("G316", ["10 FOR I=1 TO 3", "20 NEXT I", "30 PRINT I", "40 FOR J=5 TO 1", "50 NEXT J", "60 PRINT J", "RUN"] + TAIL, P + "FOR_VALUE_AFTER_LOOP, also a loop that does not start")
    add("G317", ["10 FOR I=1 TO 10", "20 IF I=3 THEN GOTO 50", "30 NEXT I", "40 GOTO 60", "50 PRINT I", "60 END", "RUN"] + TAIL, P + "variable after a jump out of the loop")
    add("G318", ["10 FOR I=1 TO 2", "20 FOR J=1 TO 2", "30 PRINT I;J", "40 NEXT I,J", "RUN"] + TAIL, P + "FOR_NESTING_CHECK NEXT I,J")
    add("G319", ["10 FOR I=1 TO 2", "20 FOR J=1 TO 2", "30 PRINT I;J", "40 NEXT J,I", "RUN"] + TAIL, P + "FOR_NESTING_CHECK NEXT J,I")
    add("G320", ["10 FOR I=1 TO 2", "20 FOR J=1 TO 2", "30 NEXT I", "40 NEXT J", "RUN"] + TAIL, P + "FOR_NESTING_CHECK wrong order")
    add("G321", ["10 FOR I=1 TO 3", "20 PRINT I", "30 FOR I=5 TO 6", "40 PRINT I", "50 NEXT I", "60 NEXT I", "RUN"] + TAIL, P + "FOR_REENTRY same variable inside its loop")
    add("G322", ["10 N=0", "20 FOR I=1 TO 3", "30 N=N+1", "40 IF N<5 THEN GOTO 20", "50 PRINT I;N", "RUN"] + TAIL, P + "FOR_REENTRY jump back to the FOR line")
    add("G323", ["10 FOR I=1 TO 3", "20 GOTO 40", "30 NEXT I", "40 PRINT I", "50 GOTO 30", "RUN"] + TAIL, P + "FOR_REENTRY jump out and into the NEXT", reinit=True)
    for k, n in enumerate((3, 7, 8, 9)):
        add("G324_%d" % k, ["10 N=%d" % n, "20 GOSUB 100", "30 END", "100 N=N-1", "110 IF N>0 THEN GOSUB 100", "120 PRINT N", "130 RETURN", "RUN"] + TAIL,
            P + "GOSUB_RECURSION depth %d" % n, reinit=(n >= 8))
    add("G325", ["PRINT +5", "A=+3", "PRINT A", "PRINT -(-5)", "PRINT - -5", "PRINT 5--5", "PRINT 5+-5"] + TAIL, P + "unary plus and minus (mandatory check)")
    add("G326", ['DIM A$(10)', 'A$="HELLO"', 'PRINT A$(1,1)', 'PRINT A$(2)', 'PRINT A$(1)(1)', 'PRINT A$(5,5)', 'PRINT A$(1,1)+A$(2,2)'] + TAIL, P + "strings as arrays of characters")
    add("G327", ['DIM A$(10),B$(10)', 'A$="AB"', 'B$="CD"', 'PRINT A$+B$', 'A$=A$+B$', 'IF A$=B$ THEN PRINT "EQ"', 'IF A$<B$ THEN PRINT "LT"'] + TAIL, P + "string concatenation and comparison")
    add("G328", ["10 A=1", "20 IF A=1 THEN PRINT \"A\": PRINT \"B\"", "30 IF A=2 THEN PRINT \"C\": PRINT \"D\"", "RUN"] + TAIL, P + "IF...THEN with several statements")
    add("G329", ["10 IF 1 THEN PRINT \"T\"", "20 IF 0 THEN PRINT \"F\"", "30 IF 5 THEN PRINT \"N\"", "RUN"] + TAIL, P + "IF with a number as condition")
    add("G330", ["10 A=3", "20 ON A GOTO 100,200", "RUN"] + TAIL, P + "ON...GOTO (not in the dialect?)")
    add("G331", ["10 GOTO 10+20", "20 PRINT 1", "30 PRINT 2", "RUN", "10 A=20", "15 GOTO A", "RUN"] + TAIL, P + "computed GOTO")


# ------------------------------------------------------------------ area 4: tables
KW = {  # one program line (or direct statement) per keyword, to see the token
    "LET": "LET A=1", "PRINT": "PRINT 1", "INPUT": "INPUT A", "IF": "IF A=1 THEN 10", "THEN": "IF A=1 THEN A=2", "GOTO": "GOTO 10",
    "GOSUB": "GOSUB 10", "RETURN": "RETURN", "FOR": "FOR I=1 TO 2", "TO": "FOR I=1 TO 2", "STEP": "FOR I=1 TO 5 STEP 2", "NEXT": "NEXT I", "END": "END",
    "REM": "REM X", "DIM": "DIM A(5)", "CALL": "CALL 64", "TAB": "TAB 5", "POKE": "POKE 4,1", "PLOT": "PLOT 1,2", "HLIN": "HLIN 1,2 AT 3",
    "VLIN": "VLIN 1,2 AT 3", "COLOR=": "COLOR=5", "AT": "HLIN 1,2 AT 3", "AND": "IF A=1 AND B=2 THEN 10", "OR": "IF A=1 OR B=2 THEN 10",
    "NOT": "IF NOT A THEN 10", "MOD": "A=5 MOD 2", "ABS": "A=ABS(5)", "SGN": "A=SGN(5)", "SIGN": "A=SGN(5)", "RND": "A=RND(5)", "LEN(": "A=LEN(A$)",
    "PEEK": "A=PEEK(4)", "USR": "A=USR(0)", "HIMEM=": "HIMEM=4000", "LOMEM=": "LOMEM=1000", "HIMEM": "A=HIMEM", "LOMEM": "A=LOMEM", "COLOR": "A=COLOR",
    "LIST": "LIST", "RUN": "RUN", "AUTO": "AUTO 10", "DEL": "DEL 1,2", "SCR": "SCR", "CLR": "CLR", "OFF": "OFF", "VTAB": "VTAB 5", "OUT": "OUT 5 TO 4",
    "INP": "A=INP(5)", "INPX": "INPX", "RNDX": "A=RNDX(5)", "^": "A=2^3", "#": "IF A#B THEN 10", "<>": "IF A<>B THEN 10", "<=": "IF A<=B THEN 10",
    ">=": "IF A>=B THEN 10", "<": "IF A<B THEN 10", ">": "IF A>B THEN 10", "=": "A=1", "+": "A=1+2", "-": "A=1-2", "*": "A=1*2", "/": "A=1/2",
    ",": "PRINT 1,2", ";": "PRINT 1;2", ":": "A=1: B=2", "(": "A=(1)", ")": "A=(1)", '"': 'PRINT "A"', "$": "A$=\"X\"",
}
DUMP = ["9000 Z=PEEK(204)+256*PEEK(205)-1", "9010 FOR Y=PEEK(74)+256*PEEK(75) TO Z", "9020 PRINT PEEK(Y);\" \";", "9030 NEXT Y", "9040 PRINT", "9050 END"]
PTRS = ["9100 PRINT \"LOMEM=\";PEEK(74)+256*PEEK(75);\" HIMEM=\";PEEK(76)+256*PEEK(77)", "9110 PRINT \"PP=\";PEEK(202)+256*PEEK(203);\" PV=\";PEEK(204)+256*PEEK(205)",
        "9120 PRINT \"FOR=\";PEEK(251);\" GOSUB=\";PEEK(252)", "9130 PRINT \"RND=\";PEEK(78)+256*PEEK(79)", "9140 PRINT \"LINE=\";PEEK(220)+256*PEEK(221);\" VERB=\";PEEK(224)+256*PEEK(225)",
        "9150 END"]


def area4():
    P = "area 4 "
    # display and keyboard codes: blocks of 8 codes written to the display port (-12270), alone in the file
    for b in range(32):
        a, z = 8 * b, 8 * b + 7
        add("G4C%02d" % b, ["10 FOR C=%d TO %d" % (a, z), "20 IF PEEK(-12270)>127 THEN GOTO 20", "30 PRINT C;\"=\";", "40 IF PEEK(-12270)>127 THEN GOTO 40",
                            "50 POKE -12270,C", "60 PRINT", "70 NEXT C", "80 END", "RUN"] + ["PRINT 7"], P + "display codes %d..%d written to the port" % (a, z), reinit=True)
    # keywords and tokens: the program bytes after a line with the keyword (first 12 bytes from PP) and the listing
    n = 0
    for kw in sorted(KW):
        n += 1
        line = KW[kw]
        stmt = "10 " + line
        lines = [stmt, "LIST"]
        dump = ["9200 FOR Y=PEEK(202)+256*PEEK(203) TO PEEK(202)+256*PEEK(203)+11", "9210 PRINT PEEK(Y);\" \";", "9220 NEXT Y", "9230 PRINT", "9240 END"]
        add("G4K%02d" % n, lines + dump + ["GOTO 9200"], P + "keyword/token %s" % kw, reinit=kw in ("OFF", "AUTO", "USR", "CALL", "HIMEM=", "LOMEM="))
    # memory pointers after an action (program lines 9100.. print them)
    acts = [("G4P01", "baseline", []), ("G4P02", "after a program line", ["10 PRINT 1"]), ("G4P03", "after DIM A(10)", ["DIM A(10)"]),
            ("G4P04", "after A=5", ["A=5"]), ("G4P05", "after DIM A$(10) and a value", ["DIM B$(10)", 'B$="ABC"']),
            ("G4P06", "after DIM of an array and a string", ["DIM A(10)", "DIM B$(5)"]), ("G4P07", "after two programs lines and two variables", ["10 A=1", "20 B=2", "RUN"]),
            ("G4P08", "after CLR", ["A=5", "CLR"]), ("G4P09", "after SCR", ["10 PRINT 1", "SCR"])]
    for cid, what, pre in acts:
        add(cid, pre + PTRS + ["GOTO 9100"], P + "pointers " + what)
    add("G4P10", ["10 FOR I=1 TO 2", "20 FOR J=1 TO 2", "30 GOSUB 100", "40 NEXT J", "50 NEXT I", "60 END", "100 GOSUB 200", "110 RETURN", "200 GOSUB 9100",
                  "210 RETURN"] + PTRS[:-1] + ["9150 RETURN", "RUN"], P + "pointers inside two FORs and three GOSUBs")
    add("G4P11", ["LOMEM=1000"] + PTRS + ["GOTO 9100"], P + "pointers after LOMEM=1000", reinit=True)
    add("G4P12", ["HIMEM=3000"] + PTRS + ["GOTO 9100"], P + "pointers after HIMEM=3000", reinit=True)
    # variable layout: dump of the variables area after each kind of variable
    kinds = [("G4V01", "numeric variable A=5", ["A=5"]), ("G4V02", "numeric variables A=5, AB=-3", ["A=5", "AB=-3"]),
             ("G4V03", "numeric array DIM A(3)", ["DIM A(3)", "A(1)=7"]), ("G4V04", "string DIM A$(5) = ABC", ["DIM A$(5)", 'A$="ABC"']),
             ("G4V05", "numeric array and string", ["DIM A(2)", "DIM B$(4)", 'B$="XY"', "A(2)=9"]), ("G4V06", "FOR variable inside the loop", ["10 FOR I=1 TO 3", "20 GOSUB 9000", "30 NEXT I", "40 END"]),
             ("G4V07", "A=32767 and A=-32767", ["A=32767", "B=-32767"])]
    for cid, what, pre in kinds:
        if cid == "G4V06":
            add(cid, pre + DUMP + ["9050 RETURN", "RUN"], P + "variable layout " + what)
        else:
            add(cid, pre + DUMP + ["GOTO 9000"], P + "variable layout " + what)
    # program layout: first bytes from PP
    for cid, what, pre in [("G4L01", "10 PRINT 1", ["10 PRINT 1"]), ("G4L02", "two lines", ["10 PRINT \"HI\"", "20 A=5"]),
                           ("G4L03", "a line number above 255", ["300 PRINT 1", "10 A=5"]), ("G4L04", "REM", ["10 REM ABC"])]:
        add(cid, pre + ["9200 FOR Y=PEEK(202)+256*PEEK(203) TO PEEK(202)+256*PEEK(203)+23", "9210 PRINT PEEK(Y);\" \";", "9220 NEXT Y", "9230 PRINT", "9240 END",
                        "GOTO 9200"], P + "program layout " + what)
    # WozMon: entered by CALL -256 (prompt \), left by E2B3R
    wm = [("G4W01", "examine a location", ["E000", "FF00"]), ("G4W02", "range from an address", ["FF00.FF0F"]), ("G4W03", "show up to an address", ["E000", ".E00F"]),
          ("G4W04", "store bytes and examine", ["300: 12 34 56", "300.302"]), ("G4W05", "run a routine", ["E2B3R"]), ("G4W06", "a line of bad characters", ["XYZ", "G", "E000.F"]),
          ("G4W07", "an address with 5 digits", ["12345", "0300"]), ("G4W08", "lower address first range", ["10.8"]),
          ("G4W09", "ACI entry without a tape", ["C100R"])]
    for cid, what, cmds in wm:
        add(cid, ["10 PRINT 1", "CALL -256"] + cmds + ["E2B3R", "LIST", "PRINT 7"], P + "WozMon " + what, reinit=True)
    # keyboard and display ports
    add("G4X01", ["PRINT PEEK(-12272)", "PRINT PEEK(-12271)", "PRINT PEEK(-12270)", "PRINT PEEK(-12269)"], P + "the four PIA ports (D010..D013)")
    add("G4X02", ["10 IF PEEK(-12271)<128 THEN GOTO 10", "20 PRINT PEEK(-12272)", "RUN", "A"] + TAIL, P + "key code of A (keyboard port)", reinit=True)
    add("G4X03", ["10 IF PEEK(-12271)<128 THEN GOTO 10", "20 PRINT PEEK(-12272)", "30 GOTO 10", "RUN", "A", "1", "@", " "], P + "key codes of A, 1, @ and a space", reinit=True)
    # characters typed that BASIC may reject: the keyboard forces upper case in the card
    add("G4X04", ["PRINT \"A!#$%&'()*+,-./\"", "PRINT \"[]\\^_@`{|}~\""] + TAIL, P + "printable characters in a string")


# ------------------------------------------------------------------ area 5: procedures
def area5():
    P = "area 5 "
    add("G501", ["10 PRINT 5", "20 END", "CALL -256", "E2B3R", "LIST", "RUN"], P + "REENTER_BASIC after CALL -256", reinit=True)
    add("G502", ["10 PRINT 5", "CALL -256", "E000R", "LIST", "PRINT 7"], P + "re-enter at E000R (the program is lost?)", reinit=True)
    add("G503", ["CALL -256", "FF00.FF0F", "E2B3R", "PRINT 7"], P + "CALL_MONITOR", reinit=True)
    add("G504", ["DIM A$(10),B$(20)", 'A$="WORLD"', 'B$="HELLO "', "B$(LEN(B$)+1)=A$", "PRINT B$", "PRINT LEN(B$)"], P + "CONCAT_STRINGS")
    add("G505", ["10 A=5", "20 END", "30 PRINT A", "40 END", "RUN", "GOTO 30", "PRINT A"], P + "CONTINUE after END with GOTO")
    add("G506", ["10 A=5", "20 PRINT A", "30 END", "RUN", "GOTO 20", "PRINT A"], P + "CONTINUE variables kept after the program ended")
    add("G507", ["10 K=0", "20 IF PEEK(-12271)>127 THEN K=PEEK(-12272)", "30 PRINT K", "40 END", "RUN"], P + "READ_KEY, no key waiting")
    add("G508", ["10 IF PEEK(-12271)<128 THEN GOTO 10", "20 K=PEEK(-12272)", "30 PRINT K", "40 END", "RUN", "A"], P + "READ_KEY, key A", reinit=True)
    add("G509", ["10 IF PEEK(-12270)>127 THEN GOTO 10", "20 POKE -12270,193", "30 PRINT", "40 END", "RUN"], P + "PRINT_CODE 193", reinit=True)
    add("G510", ["10 FOR C=193 TO 200", "20 IF PEEK(-12270)>127 THEN GOTO 20", "30 POKE -12270,C", "40 NEXT C", "50 PRINT", "60 END", "RUN"], P + "PRINT_CODE 193..200", reinit=True)
    add("G511", ["4A.4B", "800.80F"], P + "program pointers and area as the SAVE_PROGRAM step reads them (monitor)", reinit=True)


def build_all():
    cases.extend(g1.build())
    area2(); area3(); area4(); area5()
    ids = [c["id"] for c in cases]
    assert len(ids) == len(set(ids)), [i for i in ids if ids.count(i) > 1]
    return cases


def main():
    new = build_all()
    old = json.load(open(g1.TESTS, encoding="utf-8"))
    kept = [c for c in old if not str(c.get("source", "")).startswith("gaps:")]
    tmp = g1.TESTS + ".new"
    json.dump(kept + new, open(tmp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    os.replace(tmp, g1.TESTS)
    print("%d cases kept, %d gaps cases written (%d reinit)" % (len(kept), len(new), sum(1 for c in new if c.get("reinit"))))


if __name__ == "__main__":
    main()
