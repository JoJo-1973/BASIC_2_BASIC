"""Block B29-dos-seq (ids XS...): DOS statements in their natural sequence (create, write, close, open, read; save, load, rename, delete, catalogue).
The examples of the manual (B28-ex-dos) are fragments run alone; here each case sets up what the statement needs. The disk images are restored before every case by RUN_ALL.ps1."""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
T = "MC6845|1870|COMX|VIS"
Q = '"'
CL = "CPOS(0,0):CLS"
CASES = []


def add(title, keys, why, wait=60):
    CASES.append({"id": "XS%d %s" % (len(CASES) + 1, title), "machines": ["box"], "block": "B29-dos-seq", "title": title,
                  "description": why + " [observation: screenshot; no printer; disk images restored before the case]",
                  "raw_keys": keys, "no_printer": True, "wait_s": wait, "screen_only": True, "covers": [], "base": "box", "shot_title": T})


SAVE = ["NEW", '10 PRINT "HI"', 'DOS SAVE,"TST"']
add("SAVE then CAT", SAVE + [CL, "DOS CAT"], "DOS SAVE of a program, then the catalogue: does TST appear (type BAS)?")
add("SAVE, NEW, LOAD, LIST, RUN", SAVE + ["NEW", 'DOS LOAD,"TST"', CL, "LIST", "RUN"], "The saved program comes back with DOS LOAD: LIST shows line 10, RUN prints HI.")
add("SAVE, REN, CAT", SAVE + ['DOS REN,"TST","TST2"', CL, "DOS CAT"], "DOS REN of the saved file, then the catalogue.")
add("SAVE, DEL, CAT", SAVE + ['DOS DEL,"TST"', CL, "DOS CAT"], "DOS DEL of the saved file, then the catalogue.")
add("SAVE, DEL, LOAD", SAVE + ['DOS DEL,"TST"', 'DOS LOAD,"TST"'], "After the delete, DOS LOAD of the same name: which error?")
add("SAVE machine code, CAT", ["NEW", 'DOS SAVE,"GAME",@4400,@4500', CL, "DOS CAT"], "DOS SAVE of a memory area, then the catalogue: type of the entry.")
PROG = ["10 DIM B(5),Y(5)", "20 FOR I=1 TO 5", '30 A$(I)="N"+STR$(I)', "40 B(I)=I*10", "50 NEXT I", '60 DOS CREATE,*1,"T1"', "70 DOS WRITE,*1,A$(5),B(5)",
        "80 DOS CLOSE,*1", '90 DOS OPEN,*1,"T1"', "100 DOS READ,*1,X$(5),Y(5)", "110 DOS CLOSE,*1", "120 FOR I=1 TO 5", "130 PRINT X$(I);Y(I)", "140 NEXT I"]
add("CREATE, WRITE, CLOSE, OPEN, READ in a program", ["NEW"] + PROG + [CL, "RUN"], "A sequential file written and read back inside one program: the five names and numbers.")
add("CREATE, WRITE, CLOSE, then CAT", ["NEW"] + PROG[:8] + [CL, "RUN", "DOS CAT"], "The data file T1 in the catalogue after the write.")
PROG2 = ["10 DIM B(5),Y(5)", "20 FOR I=1 TO 5", '30 A$(I)="N"+STR$(I)', "40 B(I)=I*10", '50 C$(I)="J"+STR$(I)', "60 NEXT I", '70 DOS CREATE,*1,"T2"',
         "80 DOS WRALT,*1,A$(5),B(5),C$(5)", "90 DOS CLOSE,*1", '100 DOS OPEN,*1,"T2"', "110 DOS RDALT,*1,X$(5),Y(5),Z$(5)", "120 DOS CLOSE,*1", "130 FOR I=1 TO 5", "140 PRINT X$(I);Y(I);Z$(I)", "150 NEXT I"]
add("WRALT then RDALT in a program", ["NEW"] + PROG2 + [CL, "RUN"], "Alternating write and read of three arrays: five lines of name, number, job.")
PROG3 = ["10 REM", '20 A$(1)="A1":A$(2)="A2":A$(3)="A3"', '30 DOS CREATE,*1,"T3"', "40 DOS WRITE,*1,A$(3)", "50 DOS CLOSE,*1", '60 DOS APPF,*1,"T3"', "70 DOS WRITE,*1,A$(3)", "80 DOS CLOSE,*1",
         '90 DOS OPEN,*1,"T3"', "100 DOS READ,*1,X$(6)", "110 DOS CLOSE,*1", "120 FOR I=1 TO 6", "130 PRINT X$(I)", "140 NEXT I"]
add("APPF appends to a file", ["NEW"] + PROG3 + [CL, "RUN"], "Three strings written, the file reopened with APPF and three more written: six strings read back.")
add("OPEN of a missing file", ["NEW", 'DOS OPEN,*1,"NOFILE"'], "DOS OPEN of a file that does not exist: the error.")
add("CLOSE without OPEN", ["NEW", "DOS CLOSE,*1"], "DOS CLOSE of a file that was never opened: the error (ERR CODE 133 in B28).")
add("CAT of the second drive", [CL, "DOS CAT /2"], "The catalogue of the disk in drive 2.")
add("DOS CAT of drive 1", [CL, "DOS CAT"], "The catalogue of the disk in drive 1, on the restored image.")


def main():
    cases = [c for c in CASES if c]
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if c.get("block") != "B29-dos-seq"]
    print("%d cases" % len(cases))
    if "--dry" in sys.argv:
        return 0
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + cases, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
