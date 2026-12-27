"""Block B32-rulet-dos (ids XN...): the battery of Rule T (docs/rules/rule-t.md) for the 15 COMX DOS entries
CAT SAVE LOAD RUN URUN DEL REN NEW CREATE OPEN CLOSE GETRD GETWR APPF WRALT (layer 550001, box configuration, DOS V1.4).
The disk images are restored before every case, so each case starts from the original disk. Per entry: no argument, a part left out, one argument too many,
lowest / highest / outside a limit, number against string, literal against variable, direct and in a program. Output stays short (CPOS(0,0):CLS on one line first).
The results go into data/sources/comx35/coverage_rulet_dos.csv (case, entry, property, input, result, error number)."""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
T = "MC6845|1870|COMX|VIS"
CL = "CPOS(0,0):CLS"
Q = '"'
CASES = []


def add(entry, prop, title, keys):
    CASES.append({"id": "XN%d %s: %s" % (len(CASES) + 1, entry, title), "machines": ["box"], "block": "B32-rulet-dos", "title": "%s: %s" % (entry, title),
                  "description": "Rule T battery, entry DOS %s, property %s: %s [observation: screenshot; no printer]" % (entry, prop, title), "raw_keys": keys,
                  "no_printer": True, "wait_s": 30, "screen_only": True, "covers": [], "base": "box", "shot_title": T, "rulet_entry": "DOS " + entry, "rulet_property": prop})


def D(entry, prop, title, cmds):
    add(entry, prop, title, [CL] + cmds)


def P(entry, prop, title, lines):
    add(entry, prop, title, ["NEW"] + lines + [CL, "RUN"])


def E(entry, prop, title, setup, cmds):
    """setup runs first (output may scroll away), then the screen is cleared and cmds run: the result of cmds stays visible"""
    add(entry, prop, title, setup + [CL] + cmds)


def S(x):
    return Q + x + Q


PROG = '10 PRINT "HI"'
# ---- CAT -----------------------------------------------------------------------------------------------------------------------------------------------
D("CAT", "SYNTAX", "no argument", ["DOS CAT"])
D("CAT", "SYNTAX", "drive 1", ["DOS CAT /1"])
D("CAT", "SYNTAX", "drive 2", ["DOS CAT /2"])
D("CAT", "LIMITS", "drive 0", ["DOS CAT /0"])
D("CAT", "LIMITS", "drive 3", ["DOS CAT /3"])
D("CAT", "LIMITS", "drive 9", ["DOS CAT /9"])
D("CAT", "SYNTAX", "drive without slash", ["DOS CAT 1"])
D("CAT", "SYNTAX", "two drives", ["DOS CAT /1/2"])
D("CAT", "PARAMETER_TYPES", "a string", ["DOS CAT " + S("A")])
D("CAT", "SYNTAX", "with parentheses", ["DOS CAT ()"])
P("CAT", "EFFECT", "in a program", ["10 DOS CAT", '20 PRINT "AFTER"'])
# ---- SAVE ----------------------------------------------------------------------------------------------------------------------------------------------
D("SAVE", "SYNTAX", "no argument", ["DOS SAVE"])
D("SAVE", "SYNTAX", "name only, no program in memory", ["DOS SAVE,@T1@".replace("@", Q)])
E("SAVE", "EFFECT", "name, then catalogue", ["NEW", PROG], ["DOS SAVE," + S("T1"), "DOS CAT"])
E("SAVE", "PARAMETER_TYPES", "a number as name", ["NEW", PROG], ["DOS SAVE,1"])
E("SAVE", "PARAMETER_TYPES", "a string variable as name", ["NEW", PROG, 'A$="T2"'], ["DOS SAVE,A$", "DOS CAT"])
E("SAVE", "LIMITS", "empty name", ["NEW", PROG], ["DOS SAVE," + S("")])
E("SAVE", "LIMITS", "one character name", ["NEW", PROG], ["DOS SAVE," + S("A"), "DOS CAT"])
E("SAVE", "LIMITS", "eight character name", ["NEW", PROG], ["DOS SAVE," + S("ABCDEFGH"), "DOS CAT"])
E("SAVE", "LIMITS", "nine character name", ["NEW", PROG], ["DOS SAVE," + S("ABCDEFGHI"), "DOS CAT"])
E("SAVE", "LIMITS", "name with a space", ["NEW", PROG], ["DOS SAVE," + S("A B"), "DOS CAT"])
E("SAVE", "EFFECT", "name of an existing file", ["NEW", PROG], ["DOS SAVE," + S("DEMO"), "DOS CAT"])
E("SAVE", "EFFECT", "name of a protected file (BOOT)", ["NEW", PROG], ["DOS SAVE," + S("BOOT"), "DOS CAT"])
E("SAVE", "SYNTAX", "drive 2", ["NEW", PROG], ["DOS SAVE," + S("T1") + "/2", "DOS CAT /2"])
E("SAVE", "LIMITS", "drive 3", ["NEW", PROG], ["DOS SAVE," + S("T1") + "/3"])
E("SAVE", "SYNTAX", "two names", ["NEW", PROG], ["DOS SAVE," + S("T1") + "," + S("T2")])
D("SAVE", "SYNTAX", "machine code, both addresses", ["DOS SAVE," + S("M1") + ",@4400,@4500", "DOS CAT"])
D("SAVE", "LIMITS", "machine code, start above end", ["DOS SAVE," + S("M1") + ",@4500,@4400"])
D("SAVE", "LIMITS", "machine code, start equal to end", ["DOS SAVE," + S("M1") + ",@4400,@4400"])
D("SAVE", "SYNTAX", "machine code, start address only", ["DOS SAVE," + S("M1") + ",@4400", "DOS CAT"])
D("SAVE", "LIMITS", "machine code, address 0", ["DOS SAVE," + S("M1") + ",@0,@FF"])
D("SAVE", "LIMITS", "machine code, address @FFFF", ["DOS SAVE," + S("M1") + ",@FF00,@FFFF"])
D("SAVE", "PARAMETER_TYPES", "machine code, decimal addresses", ["DOS SAVE," + S("M1") + ",17408,17664"])
D("SAVE", "SYNTAX", "machine code, B form", ["DOS SAVE," + S("M1") + ",@4400,@4500,B", "DOS CAT"])
P("SAVE", "EFFECT", "in a program", ['10 DOS SAVE,"T3"', '20 PRINT "AFTER"'])
# ---- LOAD ----------------------------------------------------------------------------------------------------------------------------------------------
D("LOAD", "SYNTAX", "no argument", ["DOS LOAD"])
D("LOAD", "ERRORS", "missing file", ["DOS LOAD," + S("NOFILE")])
D("LOAD", "EFFECT", "existing BASIC program, then list", ["DOS LOAD," + S("DEMO"), "LIST 10,20"])
D("LOAD", "PARAMETER_TYPES", "a number as name", ["DOS LOAD,1"])
D("LOAD", "PARAMETER_TYPES", "a string variable as name", ['A$="DEMO"', "DOS LOAD,A$", "LIST 10,20"])
D("LOAD", "LIMITS", "empty name", ["DOS LOAD," + S("")])
D("LOAD", "LIMITS", "nine character name", ["DOS LOAD," + S("DEMODEMOD")])
D("LOAD", "SYNTAX", "drive 2", ["DOS LOAD," + S("BOOT") + "/2"])
D("LOAD", "LIMITS", "drive 3", ["DOS LOAD," + S("DEMO") + "/3"])
D("LOAD", "SYNTAX", "two names", ["DOS LOAD," + S("DEMO") + "," + S("BOOT")])
E("LOAD", "EFFECT", "replaces the program in memory", ["NEW", PROG], ["DOS LOAD," + S("DEMO"), "LIST 10,20"])
D("LOAD", "EFFECT", "a machine code file (HELP)", ["DOS LOAD," + S("HELP")])
P("LOAD", "EFFECT", "in a program", ['10 DOS LOAD,"DEMO"', '20 PRINT "AFTER"'])
# ---- RUN -----------------------------------------------------------------------------------------------------------------------------------------------
D("RUN", "SYNTAX", "no argument", ["DOS RUN"])
D("RUN", "ERRORS", "missing file", ["DOS RUN," + S("NOFILE")])
D("RUN", "EFFECT", "existing BASIC program", ["DOS RUN," + S("DEMO")])
D("RUN", "PARAMETER_TYPES", "a number as name", ["DOS RUN,1"])
D("RUN", "PARAMETER_TYPES", "a string variable as name", ['A$="DEMO"', "DOS RUN,A$"])
D("RUN", "LIMITS", "empty name", ["DOS RUN," + S("")])
D("RUN", "SYNTAX", "drive 2", ["DOS RUN," + S("DEMO") + "/2"])
D("RUN", "SYNTAX", "two names", ["DOS RUN," + S("DEMO") + "," + S("BOOT")])
D("RUN", "EFFECT", "a machine code file (HELP)", ["DOS RUN," + S("HELP")])
P("RUN", "EFFECT", "in a program", ['10 DOS RUN,"DEMO"', '20 PRINT "AFTER"'])
# ---- URUN ----------------------------------------------------------------------------------------------------------------------------------------------
D("URUN", "SYNTAX", "no argument", ["DOS URUN"])
D("URUN", "ERRORS", "missing file", ["DOS URUN," + S("NOFILE")])
D("URUN", "EFFECT", "the HELP utility", ["DOS URUN," + S("HELP")])
D("URUN", "EFFECT", "a BASIC file", ["DOS URUN," + S("DEMO")])
D("URUN", "PARAMETER_TYPES", "a number as name", ["DOS URUN,1"])
D("URUN", "PARAMETER_TYPES", "a string variable as name", ['A$="HELP"', "DOS URUN,A$"])
D("URUN", "LIMITS", "empty name", ["DOS URUN," + S("")])
D("URUN", "SYNTAX", "drive 2", ["DOS URUN," + S("HELP") + "/2"])
D("URUN", "SYNTAX", "two names", ["DOS URUN," + S("HELP") + "," + S("INIT")])
P("URUN", "EFFECT", "in a program", ['10 DOS URUN,"HELP"', '20 PRINT "AFTER"'])
# ---- DEL -----------------------------------------------------------------------------------------------------------------------------------------------
D("DEL", "SYNTAX", "no argument", ["DOS DEL"])
D("DEL", "ERRORS", "missing file", ["DOS DEL," + S("NOFILE")])
E("DEL", "EFFECT", "a file just saved, then catalogue", ["NEW", PROG, "DOS SAVE," + S("T1")], ["DOS DEL," + S("T1"), "DOS CAT"])
D("DEL", "EFFECT", "a protected file (BOOT)", ["DOS DEL," + S("BOOT"), "DOS CAT"])
D("DEL", "EFFECT", "an existing file (DEMO), then catalogue", ["DOS DEL," + S("DEMO"), "DOS CAT"])
D("DEL", "PARAMETER_TYPES", "a number as name", ["DOS DEL,1"])
D("DEL", "PARAMETER_TYPES", "a string variable as name", ['A$="DEMO"', "DOS DEL,A$", "DOS CAT"])
D("DEL", "LIMITS", "empty name", ["DOS DEL," + S("")])
D("DEL", "SYNTAX", "drive 2", ["DOS DEL," + S("BOOT") + "/2"])
D("DEL", "SYNTAX", "two names", ["DOS DEL," + S("DEMO") + "," + S("INIT")])
P("DEL", "EFFECT", "in a program", ['10 DOS DEL,"DEMO"', '20 PRINT "AFTER"'])
# ---- REN -----------------------------------------------------------------------------------------------------------------------------------------------
D("REN", "SYNTAX", "no argument", ["DOS REN"])
D("REN", "SYNTAX", "old name only", ["DOS REN," + S("DEMO")])
D("REN", "ERRORS", "missing old file", ["DOS REN," + S("NOFILE") + "," + S("NEW1")])
E("REN", "EFFECT", "a file just saved, then catalogue", ["NEW", PROG, "DOS SAVE," + S("T1")], ["DOS REN," + S("T1") + "," + S("T2"), "DOS CAT"])
D("REN", "ERRORS", "new name already exists", ["DOS REN," + S("DEMO") + "," + S("BOOT")])
D("REN", "EFFECT", "a protected file (BOOT)", ["DOS REN," + S("BOOT") + "," + S("BOOT2"), "DOS CAT"])
D("REN", "PARAMETER_TYPES", "numbers as names", ["DOS REN,1,2"])
D("REN", "PARAMETER_TYPES", "string variables as names", ['A$="DEMO"', 'B$="DEMO2"', "DOS REN,A$,B$", "DOS CAT"])
D("REN", "LIMITS", "nine character new name", ["DOS REN," + S("DEMO") + "," + S("ABCDEFGHI")])
D("REN", "LIMITS", "empty new name", ["DOS REN," + S("DEMO") + "," + S(""), "DOS CAT"])
D("REN", "SYNTAX", "drive 2", ["DOS REN," + S("BOOT") + "," + S("B2") + "/2"])
D("REN", "SYNTAX", "three names", ["DOS REN," + S("DEMO") + "," + S("D2") + "," + S("D3")])
P("REN", "EFFECT", "in a program", ['10 DOS REN,"DEMO","D2"', '20 PRINT "AFTER"'])
# ---- NEW -----------------------------------------------------------------------------------------------------------------------------------------------
D("NEW", "SYNTAX", "no argument", ["DOS NEW"])
D("NEW", "SYNTAX", "one argument", ["DOS NEW,1"])
D("NEW", "EFFECT", "then catalogue", ["DOS NEW", "DOS CAT"])
E("NEW", "EFFECT", "an open file is forgotten", ["DOS CREATE,*1," + S("T1")], ["DOS NEW", "DOS CLOSE,*1"])
E("NEW", "EFFECT", "BASIC program kept", ["NEW", PROG], ["DOS NEW", "LIST"])
P("NEW", "EFFECT", "in a program", ["10 DOS NEW", '20 PRINT "AFTER"'])
# ---- CREATE --------------------------------------------------------------------------------------------------------------------------------------------
D("CREATE", "SYNTAX", "no argument", ["DOS CREATE"])
D("CREATE", "SYNTAX", "name without file number", ["DOS CREATE," + S("T1")])
D("CREATE", "SYNTAX", "file number only", ["DOS CREATE,*1"])
E("CREATE", "EFFECT", "file number and name, then catalogue", [], ["DOS CREATE,*1," + S("T1"), "DOS CLOSE,*1", "DOS CAT"])
D("CREATE", "LIMITS", "file number 0", ["DOS CREATE,*0," + S("T1")])
D("CREATE", "LIMITS", "file number 7", ["DOS CREATE,*7," + S("T1")])
D("CREATE", "LIMITS", "file number 8", ["DOS CREATE,*8," + S("T1")])
D("CREATE", "LIMITS", "file number 9", ["DOS CREATE,*9," + S("T1")])
D("CREATE", "LIMITS", "file number 255", ["DOS CREATE,*255," + S("T1")])
D("CREATE", "LIMITS", "file number 256", ["DOS CREATE,*256," + S("T1")])
D("CREATE", "PARAMETER_TYPES", "file number as a variable", ["N=1", "DOS CREATE,*N," + S("T1")])
D("CREATE", "PARAMETER_TYPES", "name as a number", ["DOS CREATE,*1,5"])
D("CREATE", "PARAMETER_TYPES", "name as a string variable", ['A$="T1"', "DOS CREATE,*1,A$"])
D("CREATE", "LIMITS", "empty name", ["DOS CREATE,*1," + S("")])
D("CREATE", "LIMITS", "nine character name", ["DOS CREATE,*1," + S("ABCDEFGHI")])
D("CREATE", "ERRORS", "name of an existing file", ["DOS CREATE,*1," + S("DEMO")])
D("CREATE", "ERRORS", "same file number twice", ["DOS CREATE,*1," + S("T1"), "DOS CREATE,*1," + S("T2")])
D("CREATE", "EFFECT", "two file numbers", ["DOS CREATE,*1," + S("T1"), "DOS CREATE,*2," + S("T2")])
D("CREATE", "SYNTAX", "record length 3", ["DOS CREATE,*1," + S("T1") + ",/R(3)"])
D("CREATE", "LIMITS", "record length 0", ["DOS CREATE,*1," + S("T1") + ",/R(0)"])
D("CREATE", "LIMITS", "record length 255", ["DOS CREATE,*1," + S("T1") + ",/R(255)"])
D("CREATE", "LIMITS", "record length 256", ["DOS CREATE,*1," + S("T1") + ",/R(256)"])
D("CREATE", "LIMITS", "record length 1000", ["DOS CREATE,*1," + S("T1") + ",/R(1000)"])
D("CREATE", "SYNTAX", "record length without parentheses", ["DOS CREATE,*1," + S("T1") + ",/R3"])
D("CREATE", "SYNTAX", "record length and drive 2", ["DOS CREATE,*1," + S("T1") + ",/R(3)/2"])
D("CREATE", "SYNTAX", "drive 2", ["DOS CREATE,*1," + S("T1") + "/2"])
D("CREATE", "SYNTAX", "too many arguments", ["DOS CREATE,*1," + S("T1") + "," + S("T2")])
P("CREATE", "EFFECT", "in a program", ['10 DOS CREATE,*1,"T1"', '20 DOS CLOSE,*1', '30 PRINT "AFTER"'])
# ---- OPEN ----------------------------------------------------------------------------------------------------------------------------------------------
D("OPEN", "SYNTAX", "no argument", ["DOS OPEN"])
D("OPEN", "SYNTAX", "file number only", ["DOS OPEN,*1"])
D("OPEN", "ERRORS", "missing file", ["DOS OPEN,*1," + S("NOFILE")])
E("OPEN", "EFFECT", "a file created and closed", ["DOS CREATE,*1," + S("T1"), "DOS CLOSE,*1"], ["DOS OPEN,*1," + S("T1")])
E("OPEN", "ERRORS", "the same file number twice", ["DOS CREATE,*1," + S("T1"), "DOS CLOSE,*1", "DOS OPEN,*1," + S("T1")], ["DOS OPEN,*1," + S("T1")])
E("OPEN", "ERRORS", "the same file open on two numbers", ["DOS CREATE,*1," + S("T1"), "DOS CLOSE,*1", "DOS OPEN,*1," + S("T1")], ["DOS OPEN,*2," + S("T1")])
D("OPEN", "EFFECT", "a BASIC file as text file (DEMO)", ["DOS OPEN,*1," + S("DEMO")])
D("OPEN", "LIMITS", "file number 0", ["DOS OPEN,*0," + S("DEMO")])
D("OPEN", "LIMITS", "file number 8", ["DOS OPEN,*8," + S("DEMO")])
D("OPEN", "LIMITS", "file number 9", ["DOS OPEN,*9," + S("DEMO")])
D("OPEN", "LIMITS", "file number 256", ["DOS OPEN,*256," + S("DEMO")])
D("OPEN", "PARAMETER_TYPES", "name as a number", ["DOS OPEN,*1,5"])
D("OPEN", "PARAMETER_TYPES", "name as a string variable", ['A$="DEMO"', "DOS OPEN,*1,A$"])
D("OPEN", "LIMITS", "empty name", ["DOS OPEN,*1," + S("")])
D("OPEN", "SYNTAX", "drive 2", ["DOS OPEN,*1," + S("BOOT") + "/2"])
D("OPEN", "SYNTAX", "too many arguments", ["DOS OPEN,*1," + S("DEMO") + "," + S("BOOT")])
P("OPEN", "EFFECT", "in a program", ['10 DOS OPEN,*1,"DEMO"', '20 DOS CLOSE,*1', '30 PRINT "AFTER"'])
# ---- CLOSE ---------------------------------------------------------------------------------------------------------------------------------------------
D("CLOSE", "SYNTAX", "no argument and no file open", ["DOS CLOSE"])
D("CLOSE", "ERRORS", "a file number that is not open", ["DOS CLOSE,*1"])
E("CLOSE", "SYNTAX", "no argument with a file open", ["DOS CREATE,*1," + S("T1")], ["DOS CLOSE"])
E("CLOSE", "EFFECT", "the open file number", ["DOS CREATE,*1," + S("T1")], ["DOS CLOSE,*1"])
E("CLOSE", "ERRORS", "closed twice", ["DOS CREATE,*1," + S("T1"), "DOS CLOSE,*1"], ["DOS CLOSE,*1"])
E("CLOSE", "EFFECT", "two files open, no argument", ["DOS CREATE,*1," + S("T1"), "DOS CREATE,*2," + S("T2")], ["DOS CLOSE", "DOS CLOSE,*1"])
E("CLOSE", "ERRORS", "another file number than the open one", ["DOS CREATE,*1," + S("T1")], ["DOS CLOSE,*2"])
D("CLOSE", "LIMITS", "file number 0", ["DOS CLOSE,*0"])
D("CLOSE", "LIMITS", "file number 9", ["DOS CLOSE,*9"])
D("CLOSE", "LIMITS", "file number 256", ["DOS CLOSE,*256"])
D("CLOSE", "PARAMETER_TYPES", "a string as file number", ["DOS CLOSE,*" + S("1")])
D("CLOSE", "SYNTAX", "file number without the star", ["DOS CLOSE,1"])
D("CLOSE", "SYNTAX", "two file numbers", ["DOS CLOSE,*1,*2"])
P("CLOSE", "EFFECT", "in a program", ['10 DOS CLOSE,*1', '20 PRINT "AFTER"'])
# ---- GETRD / GETWR -------------------------------------------------------------------------------------------------------------------------------------
for _n in ("GETRD", "GETWR"):
    D(_n, "SYNTAX", "no argument", ["DOS " + _n])
    D(_n, "ERRORS", "file not open", ["DOS " + _n + ",*1,P", "PRINT P"])
    E(_n, "EFFECT", "a new file", ["DOS CREATE,*1," + S("T1")], ["DOS " + _n + ",*1,P", "PRINT P"])
    E(_n, "EFFECT", "after writing three elements", ["DIM B(3)", "B(1)=1:B(2)=2:B(3)=3", "DOS CREATE,*1," + S("T1"), "DOS WRITE,*1,B(3)"], ["DOS " + _n + ",*1,P", "PRINT P"])
    E(_n, "SYNTAX", "without the file number", ["DOS CREATE,*1," + S("T1")], ["DOS " + _n + ",P", "PRINT P"])
    E(_n, "PARAMETER_TYPES", "a string variable", ["DOS CREATE,*1," + S("T1")], ["DOS " + _n + ",*1,P$"])
    E(_n, "PARAMETER_TYPES", "a constant", ["DOS CREATE,*1," + S("T1")], ["DOS " + _n + ",*1,5"])
    E(_n, "PARAMETER_TYPES", "an array element", ["DIM B(3)", "DOS CREATE,*1," + S("T1")], ["DOS " + _n + ",*1,B(1)", "PRINT B(1)"])
    E(_n, "SYNTAX", "variable missing", ["DOS CREATE,*1," + S("T1")], ["DOS " + _n + ",*1"])
    E(_n, "SYNTAX", "two variables", ["DOS CREATE,*1," + S("T1")], ["DOS " + _n + ",*1,P,Q"])
    E(_n, "LIMITS", "file number 9", ["DOS CREATE,*1," + S("T1")], ["DOS " + _n + ",*9,P"])
    P(_n, "EFFECT", "in a program", ['10 DOS CREATE,*1,"T1"', "20 DOS " + _n + ",*1,P", "30 PRINT P", "40 DOS CLOSE,*1"])
# ---- APPF ----------------------------------------------------------------------------------------------------------------------------------------------
_mk = ["DIM B(3)", "B(1)=1:B(2)=2:B(3)=3", "DOS CREATE,*1," + S("T1"), "DOS WRITE,*1,B(3)", "DOS CLOSE,*1"]
D("APPF", "SYNTAX", "no argument", ["DOS APPF"])
D("APPF", "SYNTAX", "file number only", ["DOS APPF,*1"])
D("APPF", "ERRORS", "missing file", ["DOS APPF,*1," + S("NOFILE")])
E("APPF", "EFFECT", "a written file, then the write pointer", _mk, ["DOS APPF,*1," + S("T1"), "DOS GETWR,*1,P", "PRINT P"])
E("APPF", "EFFECT", "append and read back", _mk, ["DOS APPF,*1," + S("T1"), "B(1)=9:B(2)=8:B(3)=7", "DOS WRITE,*1,B(3)", "DOS CLOSE,*1", "DOS OPEN,*1," + S("T1"), "DIM X(6)", "DOS READ,*1,X(6)", "PRINT X(1);X(3);X(4);X(6)"])
E("APPF", "ERRORS", "file already open", _mk + ["DOS OPEN,*1," + S("T1")], ["DOS APPF,*1," + S("T1")])
E("APPF", "ERRORS", "the same file on a second number", _mk + ["DOS OPEN,*1," + S("T1")], ["DOS APPF,*2," + S("T1")])
D("APPF", "LIMITS", "file number 0", ["DOS APPF,*0," + S("DEMO")])
D("APPF", "LIMITS", "file number 9", ["DOS APPF,*9," + S("DEMO")])
D("APPF", "LIMITS", "file number 256", ["DOS APPF,*256," + S("DEMO")])
D("APPF", "PARAMETER_TYPES", "name as a number", ["DOS APPF,*1,5"])
D("APPF", "PARAMETER_TYPES", "name as a string variable", ['A$="DEMO"', "DOS APPF,*1,A$"])
D("APPF", "LIMITS", "empty name", ["DOS APPF,*1," + S("")])
D("APPF", "SYNTAX", "drive 2", ["DOS APPF,*1," + S("BOOT") + "/2"])
D("APPF", "SYNTAX", "too many arguments", ["DOS APPF,*1," + S("DEMO") + "," + S("BOOT")])
P("APPF", "EFFECT", "in a program", ['10 DOS APPF,*1,"DEMO"', '20 DOS CLOSE,*1', '30 PRINT "AFTER"'])
# ---- WRALT ---------------------------------------------------------------------------------------------------------------------------------------------
_w = ["DIM B(3),C(3)", "B(1)=1:B(2)=2:B(3)=3", "C(1)=4:C(2)=5:C(3)=6", 'A$(1)="X":A$(2)="Y":A$(3)="Z"', "DOS CREATE,*1," + S("T1")]
D("WRALT", "SYNTAX", "no argument", ["DOS WRALT"])
D("WRALT", "SYNTAX", "file number only", ["DOS WRALT,*1"])
D("WRALT", "ERRORS", "file not open", ["DIM B(3)", "DOS WRALT,*1,B(3)"])
E("WRALT", "EFFECT", "two numeric arrays, read back", _w, ["DOS WRALT,*1,B(3),C(3)", "DOS CLOSE,*1", "DOS OPEN,*1," + S("T1"), "DIM X(6)", "DOS RDALT,*1,X(3),X(3)", "PRINT X(1);X(2);X(3)"])
E("WRALT", "EFFECT", "a string and a numeric array, read back", _w, ["DOS WRALT,*1,A$(3),B(3)", "DOS CLOSE,*1", "DOS OPEN,*1," + S("T1"), "DOS RDALT,*1,Y$(3),X(3)", "PRINT Y$(1);Y$(3);X(1);X(3)"])
E("WRALT", "EFFECT", "one array", _w, ["DOS WRALT,*1,B(3)", "DOS GETWR,*1,P", "PRINT P"])
E("WRALT", "EFFECT", "arrays of different length", _w, ["DOS WRALT,*1,B(3),C(2)", "DOS GETWR,*1,P", "PRINT P"])
E("WRALT", "LIMITS", "element count 0", _w, ["DOS WRALT,*1,B(0),C(0)"])
E("WRALT", "LIMITS", "element count above the array size", _w, ["DOS WRALT,*1,B(4),C(4)"])
E("WRALT", "LIMITS", "element count 255", _w, ["DOS WRALT,*1,B(255),C(255)"])
E("WRALT", "PARAMETER_TYPES", "a constant instead of an array", _w, ["DOS WRALT,*1,5"])
E("WRALT", "PARAMETER_TYPES", "a simple variable instead of an array", _w, ["N=1", "DOS WRALT,*1,N"])
E("WRALT", "ERRORS", "an array that does not exist", _w, ["DOS WRALT,*1,Q(3)"])
E("WRALT", "LIMITS", "file number 9", _w, ["DOS WRALT,*9,B(3)"])
E("WRALT", "SYNTAX", "without the file number", _w, ["DOS WRALT,B(3),C(3)"])
E("WRALT", "SYNTAX", "without the star", _w, ["DOS WRALT,1,B(3)"])
P("WRALT", "EFFECT", "in a program", ["10 DIM B(3),C(3)", '20 DOS CREATE,*1,"T1"', "30 DOS WRALT,*1,B(3),C(3)", "40 DOS CLOSE,*1", '50 PRINT "AFTER"'])

# ---- reruns (27/12): the catalogue hid the error line, or the case ended before the DOS finished (wait 90) -----------------------------------------------------
for _t, _ks in (("SAVE a string variable as name", ["NEW", PROG, 'A$="T2"', CL, "DOS SAVE,A$", "PRINT 1"]),
                ("SAVE nine character name", ["NEW", PROG, CL, "DOS SAVE," + S("ABCDEFGHI"), "PRINT 1"]),
                ("SAVE name with a space", ["NEW", PROG, CL, "DOS SAVE," + S("A B"), "PRINT 1"]),
                ("SAVE drive 2", ["NEW", PROG, CL, "DOS SAVE," + S("T1") + "/2", "PRINT 1"]),
                ("SAVE machine code start address only", [CL, "DOS SAVE," + S("M1") + ",@4400", "PRINT 1"]),
                ("DEL BOOT", [CL, "DOS DEL," + S("BOOT"), "PRINT 1"]),
                ("DEL DEMO", [CL, "DOS DEL," + S("DEMO"), "PRINT 1"]),
                ("DEL a string variable", [CL, 'A$="DEMO"', "DOS DEL,A$", "PRINT 1"]),
                ("REN BOOT to BOOT2", [CL, "DOS REN," + S("BOOT") + "," + S("BOOT2"), "PRINT 1"]),
                ("REN string variables", [CL, 'A$="DEMO"', 'B$="DEMO2"', "DOS REN,A$,B$", "PRINT 1"]),
                ("REN empty new name", [CL, "DOS REN," + S("DEMO") + "," + S(""), "PRINT 1"])):
    add(_t.split()[0], "RERUN", "rerun: " + _t, _ks)
    CASES[-1]["wait_s"] = 40
# the saved-then-renamed and saved-then-deleted file seen in the catalogue (file at the end of the list): the catalogue of a name sorted to the end is cut at 16 lines, so read it from DOS REN with the error visible
add("REN", "RERUN", "rerun: REN of an unprotected file, then PRINT 1", ["NEW", PROG, "DOS SAVE," + S("T1"), CL, "DOS REN," + S("T1") + "," + S("T2"), "PRINT 1"])
CASES[-1]["wait_s"] = 40
for _t, _ks in (("CREATE in a program, long wait", ["NEW", '10 DOS CREATE,*1,"T1"', "20 DOS CLOSE,*1", '30 PRINT "AFTER"', CL, "RUN"]),
                ("OPEN of a missing file, long wait", [CL, "DOS OPEN,*1," + S("NOFILE"), "PRINT 1"]),
                ("LOAD DEMO, long wait", [CL, "DOS LOAD," + S("DEMO"), "PRINT 1"]),
                ("RUN DEMO, long wait", [CL, "DOS RUN," + S("DEMO"), "PRINT 1"]),
                ("URUN DEMO, long wait", [CL, "DOS URUN," + S("DEMO"), "PRINT 1"]),
                ("OPEN a file created and closed, long wait", ["DOS CREATE,*1," + S("T1"), "DOS CLOSE,*1", CL, "DOS OPEN,*1," + S("T1"), "PRINT 1"]),
                ("OPEN twice the same number, long wait", ["DOS CREATE,*1," + S("T1"), "DOS CLOSE,*1", "DOS OPEN,*1," + S("T1"), CL, "DOS OPEN,*1," + S("T1"), "PRINT 1"])):
    add(_t.split()[0], "RERUN", "rerun: " + _t, _ks)
    CASES[-1]["wait_s"] = 90

# ---- more entries and limits (request of comx35 2026-12-27-1500): READ WRITE RDALT PUTRD PUTWR, the bare DOS, file numbers *2..*6, long names --------------------------
_n0 = len(CASES)
_mk1 = ["DIM B(3)", "B(1)=1:B(2)=2:B(3)=3", "DOS CREATE,*1," + S("T1")]
_op = ["DOS CLOSE,*1", "DOS OPEN,*1," + S("T1")]
D("DOS", "SYNTAX", "bare DOS", ["DOS"])
D("DOS", "SYNTAX", "an unknown word", ["DOS X"])
D("DOS", "SYNTAX", "a number", ["DOS 1"])
D("DOS", "SYNTAX", "with parentheses", ["DOS ()"])
D("DOS", "PARAMETER_TYPES", "a string", ["DOS " + S("CAT")])
for _e, _c in (("WRITE", "DOS WRITE,*1,B(3)"), ("READ", "DOS READ,*1,X(3)"), ("RDALT", "DOS RDALT,*1,X(3),X(3)")):
    D(_e, "SYNTAX", "no argument", ["DOS " + _e])
    D(_e, "ERRORS", "file not open", ["DIM B(3),X(3)", _c])
    E(_e, "SYNTAX", "file number only", ["DOS CREATE,*1," + S("T1")], ["DOS %s,*1" % _e])
    E(_e, "LIMITS", "file number 9", ["DOS CREATE,*1," + S("T1"), "DIM B(3),X(3)"], [_c.replace("*1", "*9")])
    E(_e, "PARAMETER_TYPES", "a constant", ["DOS CREATE,*1," + S("T1")], ["DOS %s,*1,5" % _e])
    E(_e, "PARAMETER_TYPES", "a simple variable", ["DOS CREATE,*1," + S("T1"), "N=1"], ["DOS %s,*1,N" % _e])
    E(_e, "SYNTAX", "without the star", ["DOS CREATE,*1," + S("T1"), "DIM B(3),X(3)"], [_c.replace("*1", "1")])
    E(_e, "LIMITS", "element count 0", ["DOS CREATE,*1," + S("T1"), "DIM B(3),X(3)"], [_c.replace("(3)", "(0)")])
    E(_e, "LIMITS", "element count above the array size", ["DOS CREATE,*1," + S("T1"), "DIM B(3),X(3)"], [_c.replace("(3)", "(4)")])
    P(_e, "EFFECT", "in a program", ["10 DIM B(3),X(3)", '20 DOS CREATE,*1,"T1"', "30 " + _c, '40 PRINT "AFTER"'])
E("WRITE", "EFFECT", "numeric array, read back", _mk1, ["DOS WRITE,*1,B(3)"] + _op + ["DIM X(3)", "DOS READ,*1,X(3)", "PRINT X(1);X(2);X(3)"])
E("WRITE", "EFFECT", "string array, read back", ["DOS CREATE,*1," + S("T1"), 'A$(1)="X":A$(2)="Y":A$(3)="Z"'], ["DOS WRITE,*1,A$(3)"] + _op + ["DOS READ,*1,Y$(3)", "PRINT Y$(1);Y$(2);Y$(3)"])
E("WRITE", "EFFECT", "write pointer after the write", _mk1, ["DOS WRITE,*1,B(3)", "DOS GETWR,*1,P", "PRINT P"])
E("WRITE", "EFFECT", "two arrays in one statement", _mk1 + ["DIM C(3)", "C(1)=4:C(2)=5:C(3)=6"], ["DOS WRITE,*1,B(3),C(3)", "DOS GETWR,*1,P", "PRINT P"])
E("READ", "ERRORS", "more elements than written", _mk1 + ["DOS WRITE,*1,B(3)"] + _op + ["DIM X(6)"], ["DOS READ,*1,X(6)", "PRINT X(4)"])
E("READ", "PARAMETER_TYPES", "numeric data into a string array", _mk1 + ["DOS WRITE,*1,B(3)"] + _op, ["DOS READ,*1,Y$(3)", "PRINT Y$(1)"])
E("READ", "EFFECT", "read pointer after the read", _mk1 + ["DOS WRITE,*1,B(3)"] + _op + ["DIM X(3)"], ["DOS READ,*1,X(3)", "DOS GETRD,*1,P", "PRINT P"])
for _n in ("PUTRD", "PUTWR"):
    _star = "*1," if _n == "PUTRD" else ""
    D(_n, "SYNTAX", "no argument", ["DOS " + _n])
    D(_n, "ERRORS", "file not open", ["DOS %s,%s0" % (_n, _star)])
    for _v in ("0", "1", "12", "-1", "65535", "65536"):
        E(_n, "LIMITS", "position " + _v, _mk1 + ["DOS WRITE,*1,B(3)"], ["DOS %s,%s%s" % (_n, _star, _v), "DOS GETWR,*1,P", "PRINT P"])
    E(_n, "PARAMETER_TYPES", "a string position", ["DOS CREATE,*1," + S("T1")], ["DOS %s,%s%s" % (_n, _star, S("A"))])
    E(_n, "PARAMETER_TYPES", "a variable position", ["DOS CREATE,*1," + S("T1"), "N=3"], ["DOS %s,%sN" % (_n, _star)])
    E(_n, "SYNTAX", "position missing", ["DOS CREATE,*1," + S("T1")], ["DOS %s%s" % (_n, ",*1" if _n == "PUTRD" else "")])
    E(_n, "SYNTAX", "two positions", ["DOS CREATE,*1," + S("T1")], ["DOS %s,%s0,0" % (_n, _star)])
    P(_n, "EFFECT", "in a program", ['10 DOS CREATE,*1,"T1"', "20 DOS %s,%s0" % (_n, _star), '30 PRINT "AFTER"'])
for _n in range(2, 7):
    D("CREATE", "LIMITS", "file number %d" % _n, ["DOS CREATE,*%d,%s" % (_n, S("T1"))])
    D("OPEN", "LIMITS", "file number %d" % _n, ["DOS OPEN,*%d,%s" % (_n, S("DEMO"))])
for _nm, _t in (("DISKCOPY", "8 characters, existing"), ("F&M UNLOCK", "10 characters, existing"), ("F&M DISKMONITOR", "15 characters, existing"), ("F&M DISKMONITORS", "16 characters, missing")):
    D("LOAD", "LIMITS", "name " + _t, ["DOS LOAD," + S(_nm), "PRINT 1"])
    D("OPEN", "LIMITS", "name " + _t, ["DOS OPEN,*1," + S(_nm), "PRINT 1"])
    D("APPF", "LIMITS", "name " + _t, ["DOS APPF,*1," + S(_nm), "PRINT 1"])
for _nm in ("ABCDEFGH", "ABCDEFGHIJKLMNO", "ABCDEFGHIJKLMNOP"):
    E("DEL", "LIMITS", "name of %d characters after SAVE" % len(_nm), ["NEW", PROG, "DOS SAVE," + S(_nm)], ["DOS DEL," + S(_nm), "PRINT 1"])
for _c in CASES[_n0:]:
    _c["wait_s"] = 60


def main():
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not c["id"].startswith("XN")]
    for c in CASES:
        if any(k != k.upper() for k in c["raw_keys"]):
            print("lowercase key in", c["id"])
            return 1
    print("%d cases" % len(CASES))
    if "--dry" in sys.argv:
        return 0
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + CASES, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
