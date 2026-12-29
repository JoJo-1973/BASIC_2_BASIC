"""Block B34-night (ids XY...): the long unattended batch prepared on 2026-12-28 from the survey of docs/systems/comx35-open.md and the answers of comx35.
 A  DOS entries without a case (box, disk images restored before every case): WRITE READ RDALT PUTRD PUTWR, the bare DOS, file numbers *2..*6, name length 8 against 9
 B  Superboard DOS words LOCK UNLOCK LABEL INIT BOOT STARTUP FILECOPY DISKCOPY (preset superboard, FDC card)
 C  type model (comx35-open.md section 3): floating point precision, DEFINT, FNUM and INUM, literal kinds (CARD S1+1, DOS CAT /1+1 ...)
Results go into data/sources/comx35/coverage_night.csv (case, entry, property, input, base, result, error). Observation: the screenshot, short output (CPOS(0,0):CLS first)."""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
T = "MC6845|1870|COMX|VIS"
CL = "CPOS(0,0):CLS"
Q = '"'
BP = {"base": "bare_pal", "shot_title": T}
BX = {"base": "box", "shot_title": T}
SB = {"base": "superboard", "shot_title": T}
CASES = []
COUNT = [0]


def S(x):
    return Q + x + Q


def add(entry, prop, title, keys, wait=30, **ex):
    COUNT[0] += 1
    c = {"id": "XY%d %s: %s" % (COUNT[0], entry, title), "machines": ["box"], "block": "B34-night", "title": "%s: %s" % (entry, title),
         "description": "Night batch, entry %s, property %s: %s [observation: screenshot; no printer]" % (entry, prop, title), "raw_keys": keys, "no_printer": True,
         "wait_s": wait, "screen_only": True, "covers": [], "rulet_entry": entry, "rulet_property": prop}
    c.update(ex)
    CASES.append(c)


def D(entry, prop, title, cmds, **ex):
    add(entry, prop, title, [CL] + cmds, **dict(BX, **ex))


def E(entry, prop, title, setup, cmds, **ex):
    add(entry, prop, title, setup + [CL] + cmds, **dict(BX, **ex))


NUM = ["DIM B(3)", "B(1)=1:B(2)=2:B(3)=3"]
MK = ["DOS CREATE,*1," + S("T1")]
RD = ["DOS CLOSE,*1", "DOS OPEN,*1," + S("T1")]
# ---- A WRITE / READ / RDALT ---------------------------------------------------------------------------------------------------------------------------
E("DOS WRITE", "SYNTAX", "no argument", MK, ["DOS WRITE"])
E("DOS WRITE", "SYNTAX", "file number only", MK, ["DOS WRITE,*1"])
E("DOS WRITE", "EFFECT", "three numbers, then catalogue", NUM + MK, ["DOS WRITE,*1,B(3)", "DOS CLOSE,*1", "DOS CAT"])
E("DOS WRITE", "SYNTAX", "without the file number", NUM + MK, ["DOS WRITE,B(3)"])
E("DOS WRITE", "ERRORS", "file not open", NUM, ["DOS WRITE,*1,B(3)"])
E("DOS WRITE", "LIMITS", "file number 0", NUM + MK, ["DOS WRITE,*0,B(3)"])
E("DOS WRITE", "LIMITS", "file number 7", NUM + MK, ["DOS WRITE,*7,B(3)"])
E("DOS WRITE", "PARAMETER_TYPES", "a constant", MK, ["DOS WRITE,*1,5"])
E("DOS WRITE", "PARAMETER_TYPES", "a simple variable", ["X=5"] + MK, ["DOS WRITE,*1,X"])
E("DOS WRITE", "PARAMETER_TYPES", "a string variable with a length", ['A$="HELLO"'] + MK, ["DOS WRITE,*1,A$(5)"])
E("DOS WRITE", "PARAMETER_TYPES", "a string variable without a length", ['A$="HELLO"'] + MK, ["DOS WRITE,*1,A$"])
E("DOS WRITE", "SYNTAX", "two arrays", NUM + ["DIM C(2)", "C(1)=7:C(2)=8"] + MK, ["DOS WRITE,*1,B(3),C(2)"])
E("DOS WRITE", "LIMITS", "more elements than the array", NUM + MK, ["DOS WRITE,*1,B(4)"])
E("DOS WRITE", "LIMITS", "zero elements", NUM + MK, ["DOS WRITE,*1,B(0)"])
E("DOS WRITE", "SYNTAX", "record option /R(2)", NUM + ["DOS CREATE,*1," + S("T1") + ",/R(4)"], ["DOS WRITE,*1,/R(2),B(3)"])
E("DOS WRITE", "EFFECT", "in a program", ["NEW"] + ["10 DIM B(3)", "20 B(1)=1:B(2)=2:B(3)=3", '30 DOS CREATE,*1,"T1"', "40 DOS WRITE,*1,B(3)", "50 DOS CLOSE,*1", '60 PRINT "AFTER"'], ["RUN"])
E("DOS READ", "EFFECT", "numbers written and read back", NUM + ["DIM C(3)"] + MK + ["DOS WRITE,*1,B(3)"] + RD, ["DOS READ,*1,C(3)", "PRINT C(1);C(2);C(3)"])
E("DOS READ", "SYNTAX", "no argument", MK + RD, ["DOS READ"])
E("DOS READ", "SYNTAX", "file number only", MK + RD, ["DOS READ,*1"])
E("DOS READ", "ERRORS", "file not open", ["DIM C(3)"], ["DOS READ,*1,C(3)"])
E("DOS READ", "ERRORS", "empty file", ["DIM C(3)"] + MK + RD, ["DOS READ,*1,C(3)", "PRINT C(1)"])
E("DOS READ", "LIMITS", "more elements than written", NUM + ["DIM C(5)"] + MK + ["DOS WRITE,*1,B(3)"] + RD, ["DOS READ,*1,C(5)", "PRINT C(4)"])
E("DOS READ", "LIMITS", "fewer elements than written", NUM + ["DIM C(2)"] + MK + ["DOS WRITE,*1,B(3)"] + RD, ["DOS READ,*1,C(2)", "PRINT C(1);C(2)"])
E("DOS READ", "LIMITS", "file number 0", ["DIM C(3)"] + MK + RD, ["DOS READ,*0,C(3)"])
E("DOS READ", "LIMITS", "file number 7", ["DIM C(3)"] + MK + RD, ["DOS READ,*7,C(3)"])
E("DOS READ", "PARAMETER_TYPES", "a simple variable", NUM + MK + ["DOS WRITE,*1,B(3)"] + RD, ["DOS READ,*1,X", "PRINT X"])
E("DOS READ", "PARAMETER_TYPES", "a constant", NUM + MK + ["DOS WRITE,*1,B(3)"] + RD, ["DOS READ,*1,5"])
E("DOS READ", "EFFECT", "string written and read back", ['A$="HELLO"', 'B$="XXXXX"'] + MK + ["DOS WRITE,*1,A$(5)"] + RD, ["DOS READ,*1,B$(5)", "PRINT B$"])
E("DOS READ", "EFFECT", "to an address", NUM + MK + ["DOS WRITE,*1,B(3)"] + RD, ["DOS READ,*1,@4400", "PRINT PEEK(17408)"])
E("DOS READ", "PARAMETER_TYPES", "an address as an expression", NUM + MK + ["DOS WRITE,*1,B(3)"] + RD, ["DOS READ,*1,@4400+1", "PRINT PEEK(17409)"])
E("DOS READ", "SYNTAX", "record option /R(1)", NUM + ["DIM C(3)", "DOS CREATE,*1," + S("T1") + ",/R(4)", "DOS WRITE,*1,B(3)"] + RD, ["DOS READ,*1,/R(1),C(3)", "PRINT C(1)"])
E("DOS READ", "EFFECT", "in a program", ["NEW", "10 DIM C(3)", '20 DOS OPEN,*1,"DEMO"', "30 DOS READ,*1,C(3)", "40 DOS CLOSE,*1", "50 PRINT C(1)"], ["RUN"])
E("DOS RDALT", "EFFECT", "numbers written and read back alternately", NUM + ["DIM C(3)"] + MK + ["DOS WRITE,*1,B(3)"] + RD, ["DOS RDALT,*1,C(3)", "PRINT C(1);C(2);C(3)"])
E("DOS RDALT", "SYNTAX", "no argument", MK + RD, ["DOS RDALT"])
E("DOS RDALT", "SYNTAX", "file number only", MK + RD, ["DOS RDALT,*1"])
E("DOS RDALT", "ERRORS", "file not open", ["DIM C(3)"], ["DOS RDALT,*1,C(3)"])
E("DOS RDALT", "LIMITS", "file number 7", ["DIM C(3)"] + MK + RD, ["DOS RDALT,*7,C(3)"])
E("DOS RDALT", "SYNTAX", "two arrays, alternately", NUM + ["DIM C(3)", "DIM D(3)"] + MK + ["DOS WRITE,*1,B(3)", "DOS WRITE,*1,B(3)"] + RD, ["DOS RDALT,*1,C(2),D(2)", "PRINT C(1);C(2);D(1);D(2)"])
E("DOS RDALT", "PARAMETER_TYPES", "a constant", NUM + MK + ["DOS WRITE,*1,B(3)"] + RD, ["DOS RDALT,*1,5"])
# ---- PUTRD / PUTWR ------------------------------------------------------------------------------------------------------------------------------------
for _n, _g in (("PUTRD", "GETRD"), ("PUTWR", "GETWR")):
    E("DOS " + _n, "EFFECT", "pointer 2 then " + _g, NUM + MK + ["DOS WRITE,*1,B(3)"], ["DOS %s,*1,2" % _n, "DOS %s,*1,P" % _g, "PRINT P"])
    E("DOS " + _n, "SYNTAX", "no argument", MK, ["DOS " + _n])
    E("DOS " + _n, "SYNTAX", "file number only", MK, ["DOS %s,*1" % _n])
    E("DOS " + _n, "SYNTAX", "without the file number", MK, ["DOS %s,2" % _n])
    E("DOS " + _n, "LIMITS", "pointer 0", NUM + MK + ["DOS WRITE,*1,B(3)"], ["DOS %s,*1,0" % _n, "DOS %s,*1,P" % _g, "PRINT P"])
    E("DOS " + _n, "LIMITS", "pointer 1", NUM + MK + ["DOS WRITE,*1,B(3)"], ["DOS %s,*1,1" % _n, "DOS %s,*1,P" % _g, "PRINT P"])
    E("DOS " + _n, "LIMITS", "pointer 255", NUM + MK + ["DOS WRITE,*1,B(3)"], ["DOS %s,*1,255" % _n, "DOS %s,*1,P" % _g, "PRINT P"])
    E("DOS " + _n, "LIMITS", "pointer 256", NUM + MK + ["DOS WRITE,*1,B(3)"], ["DOS %s,*1,256" % _n, "DOS %s,*1,P" % _g, "PRINT P"])
    E("DOS " + _n, "LIMITS", "pointer 65535", MK, ["DOS %s,*1,65535" % _n])
    E("DOS " + _n, "LIMITS", "pointer -1", MK, ["DOS %s,*1,-1" % _n])
    E("DOS " + _n, "PARAMETER_TYPES", "a variable", ["N=2"] + NUM + MK + ["DOS WRITE,*1,B(3)"], ["DOS %s,*1,N" % _n, "DOS %s,*1,P" % _g, "PRINT P"])
    E("DOS " + _n, "PARAMETER_TYPES", "an expression", NUM + MK + ["DOS WRITE,*1,B(3)"], ["DOS %s,*1,1+1" % _n, "DOS %s,*1,P" % _g, "PRINT P"])
    E("DOS " + _n, "PARAMETER_TYPES", "a string", MK, ["DOS %s,*1,%s" % (_n, S("A"))])
    E("DOS " + _n, "PARAMETER_TYPES", "a decimal number", MK, ["DOS %s,*1,2.5" % _n])
    E("DOS " + _n, "ERRORS", "file not open", [], ["DOS %s,*1,2" % _n])
    E("DOS " + _n, "SYNTAX", "one argument too many", MK, ["DOS %s,*1,2,3" % _n])
# ---- bare DOS ---------------------------------------------------------------------------------------------------------------------------------------------
D("DOS", "SYNTAX", "no argument", ["DOS"])
D("DOS", "SYNTAX", "a number", ["DOS 1"])
D("DOS", "SYNTAX", "a string", ["DOS " + S("CAT")])
D("DOS", "SYNTAX", "an unknown word", ["DOS XYZ"])
D("DOS", "SYNTAX", "a comma", ["DOS ,"])
D("DOS", "SYNTAX", "DOSCAT typed without the space", ["DOSCAT"])
D("DOS", "EFFECT", "in a program with no word", ["NEW", "10 DOS", '20 PRINT "AFTER"', "RUN"])
# ---- file numbers *2 to *6 one by one, CREATE OPEN CLOSE ----------------------------------------------------------------------------------------------
for _k in range(2, 7):
    E("DOS CREATE", "LIMITS", "file number %d, then catalogue" % _k, [], ["DOS CREATE,*%d,%s" % (_k, S("T%d" % _k)), "DOS CLOSE,*%d" % _k, "DOS CAT"])
    E("DOS OPEN", "LIMITS", "file number %d on an existing file" % _k, ["DOS CREATE,*1," + S("T1"), "DOS CLOSE,*1"], ["DOS OPEN,*%d,%s" % (_k, S("T1")), "DOS CLOSE,*%d" % _k])
    E("DOS CLOSE", "LIMITS", "file number %d after OPEN" % _k, ["DOS CREATE,*1," + S("T1"), "DOS CLOSE,*1", "DOS OPEN,*%d,%s" % (_k, S("T1"))], ["DOS CLOSE,*%d" % _k, "DOS CLOSE,*%d" % _k])
# ---- name length 8 against 9 ------------------------------------------------------------------------------------------------------------------------
N8, N9 = "ABCDEFGH", "ABCDEFGHI"
for _w in (N8, N9):
    _l = len(_w)
    E("DOS OPEN", "LIMITS", "name of %d characters" % _l, ["DOS CREATE,*1," + S(N8), "DOS CLOSE,*1"], ["DOS OPEN,*1," + S(_w), "DOS CAT"])
    E("DOS APPF", "LIMITS", "name of %d characters" % _l, ["DOS CREATE,*1," + S(N8), "DOS CLOSE,*1"], ["DOS APPF,*1," + S(_w), "DOS CAT"])
    E("DOS DEL", "LIMITS", "name of %d characters" % _l, ["NEW", '10 PRINT "HI"', "DOS SAVE," + S(N8)], ["DOS DEL," + S(_w), "DOS CAT"])
    E("DOS LOAD", "LIMITS", "name of %d characters" % _l, ["NEW", '10 PRINT "HI"', "DOS SAVE," + S(N8), "NEW"], ["DOS LOAD," + S(_w), "LIST"])
    E("DOS RUN", "LIMITS", "name of %d characters" % _l, ["NEW", '10 PRINT "HI"', "DOS SAVE," + S(N8), "NEW"], ["DOS RUN," + S(_w)])
# ---- B Superboard DOS words --------------------------------------------------------------------------------------------------------------------------
def B(entry, prop, title, setup, cmds):
    add(entry, prop, title, setup + [CL] + cmds, **SB)

PG = ["NEW", '10 PRINT "HI"', "DOS SAVE," + S("T1")]
B("DOS LOCK", "SYNTAX", "no argument", [], ["DOS LOCK"])
B("DOS LOCK", "EFFECT", "a file, then catalogue", PG, ["DOS LOCK," + S("T1"), "DOS CAT"])
B("DOS LOCK", "EFFECT", "a locked file cannot be deleted", PG + ["DOS LOCK," + S("T1")], ["DOS DEL," + S("T1"), "DOS CAT"])
B("DOS LOCK", "SYNTAX", "option D", PG, ["DOS LOCK," + S("T1") + ",D"])
B("DOS LOCK", "SYNTAX", "option W", PG, ["DOS LOCK," + S("T1") + ",W"])
B("DOS LOCK", "SYNTAX", "drive 2", PG, ["DOS LOCK," + S("T1") + "/2"])
B("DOS LOCK", "LIMITS", "drive 3", PG, ["DOS LOCK," + S("T1") + "/3"])
B("DOS LOCK", "ERRORS", "a file that does not exist", [], ["DOS LOCK," + S("NOFILE")])
B("DOS LOCK", "PARAMETER_TYPES", "a number as name", PG, ["DOS LOCK,1"])
B("DOS LOCK", "PARAMETER_TYPES", "a string variable as name", PG + ['A$="T1"'], ["DOS LOCK,A$"])
B("DOS LOCK", "SYNTAX", "too many arguments", PG, ["DOS LOCK," + S("T1") + "," + S("T2")])
B("DOS UNLOCK", "SYNTAX", "no argument", [], ["DOS UNLOCK"])
B("DOS UNLOCK", "EFFECT", "a locked file can be deleted again", PG + ["DOS LOCK," + S("T1"), "DOS UNLOCK," + S("T1")], ["DOS DEL," + S("T1"), "DOS CAT"])
B("DOS UNLOCK", "SYNTAX", "option D", PG + ["DOS LOCK," + S("T1")], ["DOS UNLOCK," + S("T1") + ",D"])
B("DOS UNLOCK", "SYNTAX", "option W", PG + ["DOS LOCK," + S("T1")], ["DOS UNLOCK," + S("T1") + ",W"])
B("DOS UNLOCK", "SYNTAX", "drive 2", PG, ["DOS UNLOCK," + S("T1") + "/2"])
B("DOS UNLOCK", "ERRORS", "a file that is not locked", PG, ["DOS UNLOCK," + S("T1")])
B("DOS UNLOCK", "ERRORS", "a file that does not exist", [], ["DOS UNLOCK," + S("NOFILE")])
B("DOS LABEL", "SYNTAX", "no argument", [], ["DOS LABEL"])
B("DOS LABEL", "EFFECT", "a new disk name, then catalogue", [], ["DOS LABEL," + S("NEWNAME"), "DOS CAT"])
B("DOS LABEL", "LIMITS", "name of 8 characters", [], ["DOS LABEL," + S("ABCDEFGH"), "DOS CAT"])
B("DOS LABEL", "LIMITS", "name of 9 characters", [], ["DOS LABEL," + S("ABCDEFGHI"), "DOS CAT"])
B("DOS LABEL", "LIMITS", "empty name", [], ["DOS LABEL," + S("")])
B("DOS LABEL", "SYNTAX", "drive 2", [], ["DOS LABEL," + S("NEWNAME") + "/2", "DOS CAT /2"])
B("DOS LABEL", "PARAMETER_TYPES", "a number", [], ["DOS LABEL,1"])
B("DOS LABEL", "PARAMETER_TYPES", "a string variable", ['A$="VAR"'], ["DOS LABEL,A$", "DOS CAT"])
for _w in ("INIT", "BOOT", "STARTUP", "FILECOPY", "DISKCOPY"):
    B("DOS " + _w, "SYNTAX", "no argument", [], ["DOS " + _w], )
    B("DOS " + _w, "SYNTAX", "drive 2", [], ["DOS %s/2" % _w])
    B("DOS " + _w, "SYNTAX", "a string", [], ["DOS %s,%s" % (_w, S("A"))])
# ---- C type model ----------------------------------------------------------------------------------------------------------------------------------------
def C(entry, prop, title, cmds, **ex):
    add(entry, prop, title, [CL] + cmds, **dict(BP, **ex))

for _e in ("16777216+1", "16777217", "8388608+1", "8388609", "0.1+0.2", "0.1+0.2=0.3", "1/3", "2^24", "2^23", "123456789", "1234567890123", "1E38", "1E39", "1E-38", "1E-39", "-1E38", "0.170141E39", "100000*100000", "32767+1", "32768", "65535+1", "-32768-1"):
    C("PRINT", "LIMITS", "floating point value %s" % _e, ["PRINT " + _e])
C("PRINT", "EFFECT", "ten additions of 0.1", ["A=0:FOR I=1 TO 10:A=A+0.1:NEXT I:PRINT A", "PRINT A=1"])
C("PRINT", "EFFECT", "hundred additions of 0.01", ["A=0:FOR I=1 TO 100:A=A+0.01:NEXT I:PRINT A", "PRINT A=1"])
C("DEFINT", "EFFECT", "integer variable and division", ["DEFINT A:A=5:PRINT A/2"])
C("DEFINT", "LIMITS", "integer variable 32767+1", ["DEFINT A:A=32767:A=A+1:PRINT A"])
C("DEFINT", "LIMITS", "integer variable 40000", ["DEFINT A:A=40000:PRINT A"])
C("DEFINT", "EFFECT", "16777216+1 in integer mode", ["DEFINT A:A=16777216:A=A+1:PRINT A"])
C("DEFINT", "EFFECT", "a decimal assigned", ["DEFINT A:A=3.7:PRINT A"])
C("DEFINT", "EFFECT", "a negative decimal assigned", ["DEFINT A:A=-3.7:PRINT A"])
C("FNUM", "EFFECT", "FNUM(3.7)", ["PRINT FNUM(3.7)"])
C("FNUM", "EFFECT", "FNUM(4)", ["PRINT FNUM(4)"])
C("FNUM", "EFFECT", "FNUM of an integer variable", ["DEFINT A:A=5:PRINT FNUM(A)"])
C("FNUM", "EFFECT", "FNUM(-3.5)", ["PRINT FNUM(-3.5)"])
C("FNUM", "EFFECT", "FNUM(3.5)", ["PRINT FNUM(3.5)"])
C("FNUM", "EFFECT", "FNUM(2.5)", ["PRINT FNUM(2.5)"])
C("FNUM", "PARAMETER_TYPES", "FNUM of a string", ["PRINT FNUM(" + S("A") + ")"])
C("FNUM", "SYNTAX", "FNUM without argument", ["PRINT FNUM"])
C("INUM", "EFFECT", "INUM(FNUM(3.7))", ["PRINT INUM(FNUM(3.7))"])
C("INUM", "EFFECT", "INUM(3.7)", ["PRINT INUM(3.7)"])
C("INUM", "EFFECT", "INUM(-3.7)", ["PRINT INUM(-3.7)"])
C("INUM", "EFFECT", "INUM(3.5)", ["PRINT INUM(3.5)"])
C("INUM", "EFFECT", "INUM(2.5)", ["PRINT INUM(2.5)"])
C("INUM", "PARAMETER_TYPES", "INUM of a string", ["PRINT INUM(" + S("A") + ")"])
C("INUM", "SYNTAX", "INUM without argument", ["PRINT INUM"])
for _x in ("CARD S1+1", "CARD SA", "CARD S1.5"):
    add("CARD", "PARAMETER_TYPES", "literal kind: " + _x, [CL, _x, "PRINT 1"], **BX)
add("CARD", "PARAMETER_TYPES", "literal kind: variable N then CARD SN", ["N=1", CL, "CARD SN", "PRINT 1"], **BX)
add("CARD", "PARAMETER_TYPES", "literal kind: CARD B1+1", [CL, "CARD B1+1", "PRINT 1"], **BX)
add("CARD", "PARAMETER_TYPES", "literal kind: CARD B1", [CL, "CARD B1", "PRINT 1"], **BX)
add("CARD", "PARAMETER_TYPES", "literal kind: CARD P1", [CL, "CARD P1", "PRINT 1"], **BX)
add("DOS CAT", "PARAMETER_TYPES", "literal kind: /1+1", [CL, "DOS CAT /1+1"], **BX)
add("DOS CAT", "PARAMETER_TYPES", "literal kind: /A", [CL, "DOS CAT /A"], **BX)
add("DOS CAT", "PARAMETER_TYPES", "literal kind: variable drive", ["N=1", CL, "DOS CAT /N"], **BX)
add("DOS READ", "PARAMETER_TYPES", "literal kind: address 4400+1", ["DOS CREATE,*1," + S("T1"), "DOS CLOSE,*1", "DOS OPEN,*1," + S("T1"), CL, "DOS READ,*1,@4400+1"], **BX)
# ----------------------------------------------------------------------------------------------------------------------------------------------------------------


def main():
    for c in CASES:
        assert all(k == k.upper() for k in c["raw_keys"]), (c["id"], c["raw_keys"])
    print("%d cases" % len(CASES))
    if "--dry" in sys.argv:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not c["id"].startswith("XY")]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + CASES, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
