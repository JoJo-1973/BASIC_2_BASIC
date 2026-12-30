"""Appends the blocks B20-linelength and B21-edit to tests/comx35/tests.json (request of the chat "COMX" of 18/12/2026): the maximum length of a program line
(ERR CODE 39, Line buffer OVERFLOW) and the options of EDIT (manual of the Intro ver 2, section 3.11). Ids start with XL (length) and XE (edit); replaced at every run.

  python tools/testsuite/gen_comx35_lines_cases.py          (writes tests.json)
  python tools/testsuite/gen_comx35_lines_cases.py --dry

Length: a line `10 REM` + n characters; the filler is the digits 0123456789 repeated so that the screen shows where the line ends (LIST after it). First round
by coarse steps; the steps of 1 near the limit come after the result. Three kinds of line: REM with a filler, keywords (`PRINT:PRINT:...`), a long string.
EDIT: control keys go in the key file as their codes of manual A.2 (CNTL-S = $87, CNTL-C = $86, cursor keys $88-$8B, Delete $8D): an EXPERIMENT, the key file may not pass
codes above 127; the screen tells. Not tried: the Superboard ROM.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
CS, CC = "\x87", "\x86"   # manual A.2 (special characters 128-143): CNTL-S = $87, CNTL-C = $86; joystick/cursor keys $88 up, $89 right, $8A down, $8B left; Delete key $8D
UP, RIGHT, DOWN, LEFT, DEL = "\x88", "\x89", "\x8a", "\x8b", "\x8d"
CASES = []   # (block, title, keys, wait, why)


def fill(n):
    return ("0123456789" * (n // 10 + 1))[:n]


for n in (50, 70, 80, 100, 120, 127, 128, 150, 200, 250, 255, 256, 300):
    CASES.append(("B20-linelength", "line length: REM + %d characters" % n, ["NEW", "10 REM " + fill(n), "LIST"], 25,
                  "A line `10 REM` and %d filler characters (digits): ERR CODE 39 or not; LIST shows how much of the line is stored." % n))
for n in (40, 80, 120, 160):
    CASES.append(("B20-linelength", "line length: keywords, %d characters" % n, ["NEW", "10 " + ("PRINT:" * (n // 6 + 1))[:n].rstrip(":") , "LIST"], 25,
                  "A line of `PRINT:PRINT:...` of %d characters (keywords): does the limit count characters or tokens?" % n))
for n in (60, 100, 140, 200):
    CASES.append(("B20-linelength", "line length: long string, %d characters" % n, ["NEW", '10 PRINT "' + fill(n) + '"', "LIST"], 25,
                  "A line `10 PRINT \"...\"` with a string of %d characters." % n))
E1 = ["NEW", '10 PRINT "HELLO"', "EDIT 10"]
for title, ops, why in (
        ("CNTL-S at once, twice", [CS + CS], "Put the line back with CNTL-S and leave with the second CNTL-S: is the line unchanged?"),
        ("CR at once", [""], "CR instead of CNTL-S right after EDIT 10."),
        ("3 spaces, then CR", ["   "], "Move the cursor three places, then CR (a CR inside the edit mode)."),
        ("7 spaces, then CNTL-S twice", ["       " + CS + CS], "SPACE moves the cursor over `PRINT ` (7 places); then the two CNTL-S."),
        ("insert SAY", ["       ISAY" + CS + CS], "Option I at the quote (7 places): the text SAY is inserted?"),
        ("insert SAY, then CR", ["       ISAY", ""], "Option I with SAY, then CR (does CR end the insertion?)."),
        ("delete 3 characters", ["       D   " + CS + CS], "Option D, then SPACE to delete (three spaces: the characters under the cursor)."),
        ("change one character", ["       CX" + CS + CS], "Option C then X: one character changed?"),
        ("abort with CNTL-C", ["       D   " + CC], "Delete three characters and abort with CNTL-C: the line stays as it was?"),
        ("abort with CNTL-C at once", [CC], "CNTL-C right after EDIT 10."),
        ("cursor right 7 times, insert SAY", [RIGHT * 7 + "ISAY" + CS + CS], "The cursor-right key ($89) in the edit mode instead of SPACE."),
        ("cursor left after 7 spaces", ["       " + LEFT * 3 + "ISAY" + CS + CS], "Seven spaces, then cursor-left three times ($8B), then insert SAY."),
        ("cursor up and down", ["       " + UP + DOWN + "ISAY" + CS + CS], "Cursor up ($88) and down ($8A) in a one-line edit."),
        ("Delete key", ["       " + DEL + DEL + CS + CS], "The Delete key ($8D) twice after seven spaces.")):
    CASES.append(("B21-edit", "EDIT: " + title, E1 + ops + ["LIST", "PRINT 7"], 25, why + " LIST after it shows the line."))
# second round (20/12/2026): the codes $86/$87 of the first round were echoed as red glyphs and did not act (no READY). The manual A.2 lists the keyboard
# commands as Control-C, Control-S: here the raw control codes $03 and $13 (an EXPERIMENT, the screen tells). Appended at the end so that earlier ids stay.
CS3, CC3 = "\x13", "\x03"
for title, ops, why in (
        ("raw CNTL-S ($13) at once, twice", [CS3 + CS3], "Raw code $13 instead of $87: does the editor leave (READY)?"),
        ("raw: 7 spaces, then CNTL-S twice", ["       " + CS3 + CS3], "Seven spaces then $13 twice."),
        ("raw: insert SAY", ["       ISAY" + CS3 + CS3], "Option I at the quote with raw CNTL-S."),
        ("raw: delete 3 characters", ["       D   " + CS3 + CS3], "Option D with three spaces, raw CNTL-S."),
        ("raw: change one character", ["       CX" + CS3 + CS3], "Option C then X, raw CNTL-S."),
        ("raw: abort with CNTL-C ($03)", ["       D   " + CC3], "Delete three characters and abort with raw CNTL-C."),
        ("raw: abort with CNTL-C ($03) at once", [CC3], "Raw CNTL-C right after EDIT 10.")):
    CASES.append(("B21-edit", "EDIT: " + title, E1 + ops + ["LIST", "PRINT 7"], 25, why + " LIST after it shows the line."))
# third round (20/12/2026): the raw codes $13/$03 act. The cursor moves by SPACE over the detokenised text ` 10 PRINT "HELLO"` (column 0 a space, the line number in columns 1-2,
# PRINT in columns 4-8, the quote in column 10): with k spaces the option acts after column k, so 7 spaces landed inside PRINT (PRIN|T). Here k = 9 and 10.
for title, ops, why in (
        ("raw: 9 spaces, insert SAY before the quote", ["         ISAY" + CS3 + CS3], "9 spaces put the insertion before the quote (column 10)."),
        ("raw: 10 spaces, delete HELLO", ["          D     " + CS3 + CS3], "10 spaces, D and 5 spaces: the five letters HELLO deleted?"),
        ("raw: 10 spaces, change HELLO to JERRY", ["          CJERRY" + CS3 + CS3], "The example of the manual: C then JERRY replaces the five letters."),
        ("raw: one CNTL-S only after a change", ["          CJ" + CS3], "One CNTL-S after a change: does the editor stay active (the second CNTL-S leaves it)?")):
    CASES.append(("B21-edit", "EDIT: " + title, E1 + ops + ["LIST", "PRINT 7"], 25, why + " LIST after it shows the line."))
# fourth round (21/12/2026): with one CNTL-S the editor stays active and eats the next typed line (C1121: `LIST` was taken as edit commands, the P of PRINT 7 lost). How does it end?
for title, ops, why in (
        ("raw: change HELLO to JERRY, then CR", ["          CJERRY", ""], "Does a CR after the change leave the editor (and keep the change)?"),
        ("raw: change HELLO to JERRY, one CNTL-S, then CNTL-C", ["          CJERRY" + CS3 + CC3], "One CNTL-S then CNTL-C: is the change kept or discarded?"),
        ("raw: change HELLO to JERRY, CNTL-C only", ["          CJERRY" + CC3], "Abort right after the change: the line stays HELLO?")):
    CASES.append(("B21-edit", "EDIT: " + title, E1 + ops + ["LIST", "PRINT 7"], 25, why + " LIST after it shows the line."))



def main():
    cases = []
    for block, title, keys, wait, why in CASES:
        pre = "XL" if block == "B20-linelength" else "XE"
        cases.append({"id": "%s%d %s" % (pre, len([c for c in cases if c["id"].startswith(pre)]) + 1, title), "machines": ["box"], "block": block, "title": title,
                      "description": why + " [observation: screenshot; no printer]", "raw_keys": keys, "no_printer": True, "wait_s": wait, "screen_only": True, "covers": []})
    print("%d cases" % len(cases))
    if "--dry" in sys.argv:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if c.get("block") not in ("B20-linelength", "B21-edit")]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + cases, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    print("-> %s (%d cases)" % (PATH, len(keep) + len(cases)))


if __name__ == "__main__":
    sys.exit(main())
