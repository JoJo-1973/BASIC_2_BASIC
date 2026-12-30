"""Block B37-redo (ids XV...): repeat of the COMX-35 cases that gave no usable result in B33-B36, prepared on 2026-12-29 after the answers of comx35 and emulatori
 (inbox test: 2026-12-29-1130_comx35_answers-before-redo, 1215_comx35_dos-and-keys-corrections, 1230_comx35_r8-debugger-procedure).
 A  DOS WRITE/READ/RDALT after DOS NEW, with the file opened first (CREATE, OPEN, APPF) and the arrays filled (DOS manual 5.9.3-5.9.4, 5.9.11)
 B  DOS errors above 100 followed by DOS NEW, then the next command (the DOS must be initialised again after such an error)
 C  DOS LABEL and DOS DATE (Superboard words), with and without the drive, after DOS NEW
 D  DOS CAT after the 16th entry: the SPACE bar shows the next page
 E  the FOR loops of B36 as numbered programs (direct-mode FOR gives ERR CODE 11)
 F  plotter BS and VT: one RUN, typed after the ROM of the plotter is loaded (late_keys)
 G  R8 at CALL (@C040): CARD P1 first, PRINT 1 after every call (R8 itself is read on Emma with the debugger, session D06, by hand)
 H  USB CARD V1.0 (usb_super.bin) in slot 1 of the Superboard preset, selected with CARD S1
 I  keys of the Superboard monitors: the menu keys A B C D E J (MON) and 1 2 3 (DMON), sent without Enter (a key line ending in "~" has no carriage return)
Results go into data/sources/comx35/coverage_redo.csv (case, entry, property, input, base, result, error). Observation: the screenshot, short output (CPOS(0,0):CLS first)."""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
T = "MC6845|1870|COMX|VIS"
CL = "CPOS(0,0):CLS"
Q = '"'
CASES = []
COUNT = [0]
BX = {"base": "box", "shot_title": T}
SB = {"base": "superboard", "shot_title": T}
FM = {"base": "fm_eprom", "shot_title": T}
SE = {"base": "serial_eprom", "shot_title": T}


def S(x):
    return Q + x + Q


def add(entry, prop, title, keys, wait=60, **ex):
    COUNT[0] += 1
    c = {"id": "XV%d %s: %s" % (COUNT[0], entry, title), "machines": ["box"], "block": "B37-redo", "title": "%s: %s" % (entry, title),
         "description": "Repeat block, entry %s, property %s: %s [observation: screenshot; no printer]" % (entry, prop, title), "raw_keys": keys, "no_printer": True,
         "wait_s": wait, "screen_only": True, "covers": [], "rulet_entry": entry, "rulet_property": prop}
    c.update(ex)
    CASES.append(c)


NEWD = ["DOS NEW"]
NUM = ["DIM B(3)", "B(1)=1:B(2)=2:B(3)=3"]
STR = ["DIM A$(2)", 'A$(1)="HELLO":A$(2)="WORLD"']
MK = ["DOS CREATE,*1," + S("T1")]
RD = ["DOS CLOSE,*1", "DOS OPEN,*1," + S("T1")]
N8, N9 = "ABCDEFGH", "ABCDEFGHI"

# ---- A DOS WRITE / READ / RDALT after DOS NEW, file open, arrays filled -------------------------------------------------------------------------------
add("DOS NEW", "EFFECT", "DOS NEW then catalogue", [CL, "DOS NEW", "DOS CAT"], wait=60, **BX)
add("DOS WRITE", "EFFECT", "after DOS NEW, three numbers in a program", NEWD + ["NEW", "10 DIM B(3)", "20 B(1)=1:B(2)=2:B(3)=3", "30 DOS CREATE,*1," + S("T1"), "40 DOS WRITE,*1,B(3)",
    "50 DOS CLOSE,*1", "60 PRINT " + S("AFTER"), CL, "RUN"], wait=150, **BX)
add("DOS READ", "EFFECT", "after DOS NEW, numbers written and read back", NEWD + NUM + ["DIM C(3)"] + MK + ["DOS WRITE,*1,B(3)"] + RD + [CL, "DOS READ,*1,C(3)", "PRINT C(1);C(2);C(3)"], wait=150, **BX)
add("DOS WRITE", "EFFECT", "after DOS NEW, a filled string array A$(2), then catalogue", NEWD + STR + MK + [CL, "DOS WRITE,*1,A$(2)", "DOS CLOSE,*1", "DOS CAT"], wait=150, **BX)
add("DOS READ", "EFFECT", "after DOS NEW, string array written and read back", NEWD + STR + ["DIM B$(2)"] + MK + ["DOS WRITE,*1,A$(2)"] + RD + [CL, "DOS READ,*1,B$(2)", "PRINT B$(1);B$(2)"], wait=150, **BX)
add("DOS WRITE", "EFFECT", "manual example: Y$(3) filled by READ, CREATE, WRITE, CLOSE, APPF, WRITE, CLOSE", NEWD + ["NEW", "10 DIM Y$(3)", "20 DATA " + S("AA") + "," + S("BB") + "," + S("CC"),
    "30 FOR I=1 TO 3", "40 READ Y$(I)", "50 NEXT I", "60 DOS CREATE,*1," + S("DEMO"), "70 DOS WRITE,*1,Y$(3)", "80 DOS CLOSE,*1", "90 DOS APPF,*1," + S("DEMO"),
    "100 DOS WRITE,*1,Y$(3)", "110 DOS CLOSE,*1", "120 PRINT " + S("AFTER"), CL, "RUN"], wait=150, **BX)
add("DOS WRITE", "ERRORS", "after DOS NEW, a string with a length and no DIM (the case the manual calls dangerous)", NEWD + ["A$=" + S("HELLO")] + MK + [CL, "DOS WRITE,*1,A$(5)"], wait=150, **BX)
add("DOS RDALT", "EFFECT", "after DOS NEW, two arrays read alternately", NEWD + NUM + ["DIM C(3)", "DIM D(3)"] + MK + ["DOS WRITE,*1,B(3)", "DOS WRITE,*1,B(3)"] + RD +
    [CL, "DOS RDALT,*1,C(2),D(2)", "PRINT C(1);C(2);D(1);D(2)"], wait=150, **BX)

# ---- B DOS errors above 100, then DOS NEW, then the next command --------------------------------------------------------------------------------------
add("DOS OPEN", "ERRORS", "name of 9 characters, then DOS NEW, then catalogue", ["DOS CREATE,*1," + S(N8), "DOS CLOSE,*1", CL, "DOS OPEN,*1," + S(N9), "DOS NEW", "DOS CAT"], wait=90, **BX)
add("DOS APPF", "ERRORS", "name of 9 characters, then DOS NEW, then catalogue", ["DOS CREATE,*1," + S(N8), "DOS CLOSE,*1", CL, "DOS APPF,*1," + S(N9), "DOS NEW", "DOS CAT"], wait=90, **BX)
add("DOS DEL", "ERRORS", "name of 9 characters, then DOS NEW, then catalogue", ["NEW", "10 PRINT " + S("HI"), "DOS SAVE," + S(N8), CL, "DOS DEL," + S(N9), "DOS NEW", "DOS CAT"], wait=90, **BX)
add("DOS LOAD", "ERRORS", "name of 9 characters, then DOS NEW, then LOAD of the 8 characters and LIST", ["NEW", "10 PRINT " + S("HI"), "DOS SAVE," + S(N8), "NEW", CL,
    "DOS LOAD," + S(N9), "DOS NEW", "DOS LOAD," + S(N8), "LIST"], wait=90, **BX)
add("DOS WRITE", "ERRORS", "file not open, then DOS NEW, then CREATE, WRITE, CLOSE and catalogue", NUM + [CL, "DOS WRITE,*1,B(3)", "DOS NEW"] + MK + ["DOS WRITE,*1,B(3)", "DOS CLOSE,*1", "DOS CAT"], wait=150, **BX)
add("DOS WRITE", "ERRORS", "no argument, then DOS NEW, then catalogue", [CL, "DOS WRITE", "DOS NEW", "DOS CAT"], wait=90, **BX)
add("DOS READ", "ERRORS", "file not open, then DOS NEW, then PRINT 1", ["DIM C(3)", CL, "DOS READ,*1,C(3)", "DOS NEW", "PRINT 1"], wait=90, **BX)

# ---- C DOS LABEL and DOS DATE -----------------------------------------------------------------------------------------------------------------------------
for base, bn in ((SB, "Superboard preset"), (BX, "box")):
    add("DOS LABEL", "EFFECT", "after DOS NEW, name NEWNAME, then catalogue, %s" % bn, [CL] + NEWD + ["DOS LABEL," + S("NEWNAME"), "DOS CAT"], wait=60, **base)
    add("DOS DATE", "EFFECT", "after DOS NEW, date 01-01-85, then catalogue, %s" % bn, [CL] + NEWD + ["DOS DATE," + S("01-01-85"), "DOS CAT"], wait=60, **base)
add("DOS LABEL", "EFFECT", "after DOS NEW, name NEWNAME with the drive /1, then catalogue /1, Superboard preset", [CL] + NEWD + ["DOS LABEL," + S("NEWNAME") + "/1", "DOS CAT /1"], wait=60, **SB)
add("DOS DATE", "EFFECT", "after DOS NEW, date 01-01-85 with the drive /1, then catalogue /1, Superboard preset", [CL] + NEWD + ["DOS DATE," + S("01-01-85") + "/1", "DOS CAT /1"], wait=60, **SB)
add("DOS LABEL", "EFFECT", "name and then date, then catalogue, Superboard preset", [CL] + NEWD + ["DOS LABEL," + S("NEWNAME"), "DOS DATE," + S("01-01-85"), "DOS CAT"], wait=60, **SB)
add("DOS LABEL", "EFFECT", "after DOS NEW, name NEWNAME on drive 2, then catalogue /2, Superboard preset", [CL] + NEWD + ["DOS LABEL," + S("NEWNAME") + "/2", "DOS CAT /2"], wait=60, **SB)

# ---- D DOS CAT: the SPACE bar after the 16th entry --------------------------------------------------------------------------------------------------------
for t, k in (("one more file, catalogue, one space", [" "]), ("one more file, catalogue, two spaces", [" ", " "])):
    add("DOS CAT", "PAGING", t, MK + ["DOS CLOSE,*1", CL, "DOS CAT"] + k, wait=60, **BX)
add("DOS CAT", "PAGING", "catalogue of the disk as it is, one space", [CL, "DOS CAT", " "], wait=60, **BX)

# ---- E the FOR loops of B36 as numbered programs ------------------------------------------------------------------------------------------------------------
add("USB card V1.0", "ENTRY", "PEEK of the banner at C00A in a program", ["NEW", "10 FOR I=0 TO 12:PRINT CHR$(PEEK(@C00A+I));:NEXT I", CL, "RUN"], wait=60, **dict(BX, slot1_rom="usb_super.bin"))
add("EPROM switchboard", "ENTRY", "PEEK of the first bytes at C000 in a program, F&M EPROM preset", ["NEW", "10 FOR I=0 TO 7:PRINT PEEK(@C000+I);:NEXT I", CL, "RUN"], wait=60, **FM)
add("EPROM switchboard", "ENTRY", "PEEK of the first bytes at C000 in a program, serial EPROM preset", ["NEW", "10 FOR I=0 TO 7:PRINT PEEK(@C000+I);:NEXT I", CL, "RUN"], wait=60, **SE)

# ---- F plotter BS and VT: a single RUN, typed after the ROM of the plotter is loaded ---------------------------------------------------------------------------
_OLD = json.load(open(PATH, encoding="utf-8"))
for pre in ("XX6", "XX8"):
    for c in _OLD:
        if c["id"].startswith(pre + " "):
            COUNT[0] += 1
            n = dict(c)
            n["id"] = "XV%d REPEAT %s" % (COUNT[0], c["id"].split(" ", 1)[1])
            n["title"] = "REPEAT %s" % c["title"]
            n["block"] = "B37-redo"
            n["raw_keys"] = c["raw_keys"][:-1]   # no RUN in the first keys: the one RUN is the late key
            n["wait_s"] = 60
            CASES.append(n)
            break
    else:
        raise SystemExit("no case " + pre)

# ---- G R8 at CALL (@C040): CARD P1 first, PRINT 1 after every call -------------------------------------------------------------------------------------------------
for t, k in (("CARD P1, CALL (@C040,0), CALL (@C040), PRINT 1 after each", ["CARD P1", "CALL (@C040,0)", "PRINT 1", "CALL (@C040)", "PRINT 2"]),
             ("CARD P1, CALL (@C040,2), CALL (@C040), PRINT 1 after each", ["CARD P1", "CALL (@C040,2)", "PRINT 1", "CALL (@C040)", "PRINT 2"]),
             ("CARD P1, CALL (@C040,11), CALL (@C040), PRINT 1 after each", ["CARD P1", "CALL (@C040,11)", "PRINT 1", "CALL (@C040)", "PRINT 2"]),
             ("CARD P1, CALL (@C040) alone, PRINT 1", ["CARD P1", "CALL (@C040)", "PRINT 1"]),
             ("no card selected, CALL (@C040) alone, PRINT 1", ["CALL (@C040)", "PRINT 1"])):
    add("CALL (@C040)", "R8", t, [CL] + k, wait=60, **BX)

# ---- H USB CARD V1.0 in slot 1 of the Superboard preset ------------------------------------------------------------------------------------------------------------
SBU = dict(SB, slot1_rom="usb_super.bin")
for t, k in (("CARD S1 then PRINT 1", ["CARD S1", "PRINT 1"]), ("CARD S1 then USB DATE", ["CARD S1", "USB DATE"]), ("CARD S1 then USB TIME", ["CARD S1", "USB TIME"]),
             ("CARD S1 then USB CAT", ["CARD S1", "USB CAT"]), ("CARD S1 then USB CHAR", ["CARD S1", "USB CHAR"]), ("no CARD S, USB DATE (reference)", ["USB DATE"])):
    add("USB card V1.0", "ENTRY", t + ", Superboard preset", [CL] + k, wait=60, **SBU)

# ---- I keys of the monitors, one key without Enter -------------------------------------------------------------------------------------------------------------------
for k in ("A", "B", "C", "D", "E", "J"):
    add("USB MON", "KEYS", "menu key %s without Enter" % k, [CL, "USB MON", k + "~"], wait=40, **SB)
add("USB MON", "KEYS", "HEXDUMP B, then the address C000 and Enter", [CL, "USB MON", "B~", "C000"], wait=40, **SB)
for k in ("1", "2", "3"):
    add("USB DMON", "KEYS", "menu key %s without Enter" % k, [CL, "USB DMON", k + "~"], wait=40, **SB)


def main():
    for c in CASES:
        if c["raw_keys"] and c["raw_keys"][-1] == "DOS CAT":
            c["hold_note"] = "The catalogue stops after 16 entries: press SPACE (look at page 2; press SPACE again if it stops again). Say what the last page shows, then press Enter here."
    for c in CASES:
        assert all(k == k.upper() for k in c["raw_keys"]), (c["id"], c["raw_keys"])
    print("%d cases" % len(CASES))
    if "--dry" in sys.argv:
        return 0
    keep = [c for c in _OLD if c.get("block") != "B37-redo"]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + CASES, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
