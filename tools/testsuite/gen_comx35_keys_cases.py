"""Appends the pilot block B27-keys to tests/comx35/tests.json (request of comx35, message 2026-12-24-1850_comx35_keys-128-143). Ids XK, replaced at every run.

Question of comx35: which value does BASIC receive (KEY) for CNTL+A..Z, CNTL+ + - * / SPACE, the "?" key and the D7 keys (CR, ESC, DEL, arrows, joystick)?
The ROM table at $057D says raw $03 -> $8D (141), $12 -> $8C (140), $13 -> $87 (135), the manual says CNTL+C = 134 and DEL = 141.

PILOT (does the way of sending the key work at all?): the key file of Emma sends characters; a control key is sent as its raw code ($01 = CNTL+A ... $1A = CNTL+Z,
as the case "80 columns: read the board RAM and come back (CNTL-Q)" does with $11). Three ways to read the code that BASIC receives, on the bare COMX-35 (core ROM V1.00,
PAL) and on the box machine, for five keys (CNTL+A, B, C, R, S = raw $01 $02 $03 $12 $13):
  K1  the key typed inside a string at the prompt:  PRINT ASC("<key>")    (the editor may act on the key instead of storing it)
  K2  INPUT A$ in a loop of five, one key per answer, then PRINT ASC(A$)   (the code that INPUT stores)
  K3  KEY polled in a program:  10 K=KEY:IF K=0 THEN 10 / 20 PRINT K       (needs Emma to feed the key while the program runs, not at a prompt)
Not sent in the key file (they are line ends): $0A (CNTL+J) and $0D (CNTL+M, CR).

  python tools/testsuite/gen_comx35_keys_cases.py          (writes tests.json)
  python tools/testsuite/gen_comx35_keys_cases.py --dry
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
Q = '"'
T = "MC6845|1870|COMX|VIS"
KEYS = [(1, "CNTL+A"), (2, "CNTL+B"), (3, "CNTL+C"), (0x12, "CNTL+R"), (0x13, "CNTL+S")]
CASES = []


def add(title, keys, why, wait, **extra):
    CASES.append((title, keys, why, wait, extra))


for base, name in ((None, "box"), ("bare_pal", "bare COMX-35 (core ROM V1.00), PAL")):
    ex = {} if base is None else {"base": base, "shot_title": T}
    add("K1 string at the prompt: %s" % name, ["PRINT ASC(" + Q + chr(k) + Q + ")" for k, _ in KEYS],
        "Pilot of the keys 128-143. One line per key (CNTL+A, B, C, R, S = raw 1, 2, 3, 18, 19), each `PRINT ASC(\"<key>\")`: the five numbers are the codes the line editor stores; "
        "a missing number or an error line means that the key acted on the editor.", 40, **ex)
    add("K2 INPUT loop: %s" % name, ["NEW", "10 FOR I=1 TO 5", "20 INPUT A$", "30 PRINT ASC(A$)", "40 NEXT I", "RUN"] + [chr(k) for k, _ in KEYS],
        "Pilot of the keys 128-143. INPUT is answered with one control key per line (raw 1, 2, 3, 18, 19); the program prints ASC of what INPUT stored.", 50, **ex)
    add("K3 KEY polled: %s" % name, ["NEW", "10 K=KEY:IF K=0 THEN 10", "20 PRINT K", "RUN", chr(3)],
        "Pilot of the keys 128-143. The program polls KEY until a key arrives; the key file sends raw 3 (CNTL+C) after RUN. A printed number: Emma feeds a key while a program runs; "
        "the cursor still waiting: it does not.", 40, **ex)


# Second round (25/12/2026, user): `K=KEY` gave ERR CODE 42 (syntax error) on both machines in the pilot (K3). KEY is neither a function (it takes no argument: PRINT KEY(1) is tested
# in B16) nor a variable that can be assigned. These cases try every form at the prompt and in a program, one statement per line so that each error is read on its own line.
KEYFORMS_A = ["PRINT KEY", "PRINT KEY(0)", "PRINT KEY(1)", "PRINT KEY+1", "PRINT 1+KEY", "PRINT PI", "PRINT PI+1", "IF KEY=0 THEN PRINT 7", "IF KEY(0)=0 THEN PRINT 8"]
KEYFORMS_B = ["A=KEY", "PRINT A", "A=KEY(0)", "PRINT A", "A=KEY(1)", "PRINT A", "A=0+KEY", "PRINT A", "A=(KEY)", "PRINT A", "A=PI", "PRINT A"]
KEYFORMS_C = ["KEY=5", "PRINT KEY", "KEYA=5", "PRINT KEYA", "A=3:B=A+KEY"]
for base, name in ((None, "box"), ("bare_pal", "bare COMX-35, PAL")):
    ex = {} if base is None else {"base": base, "shot_title": T}
    add("K4 KEY in PRINT and IF at the prompt: %s" % name, list(KEYFORMS_A),
        "KEY investigation. Which forms of KEY (plain, with an argument, in an expression, in IF) are accepted at the prompt? PI is the control: a word that is neither assigned nor given an argument.", 40, **ex)
    add("K5 KEY assigned at the prompt: %s" % name, list(KEYFORMS_B),
        "KEY investigation. `A=KEY` gave ERR CODE 42 in a program. Which assignments from KEY are accepted at the prompt (KEY, KEY(0), KEY(1), 0+KEY, (KEY)); PI is the control.", 40, **ex)
    add("K6 KEY as a name: %s" % name, list(KEYFORMS_C),
        "KEY investigation. Is KEY a reserved word that cannot be a variable (KEY=5), and does a name that starts with it (KEYA) work? Which error?", 40, **ex)
    add("K7 KEY in a program: %s" % name, ["NEW", "10 A=KEY", "RUN", "NEW", "10 PRINT KEY", "RUN", "NEW", "10 A=KEY(0)", "RUN", "NEW", "10 IF KEY=0 THEN PRINT 7", "RUN"],
        "KEY investigation. The same forms in a program: assignment (the error of the pilot), PRINT KEY, KEY(0), IF.", 50, **ex)


# Third round (25/12/2026): in the screenshots of C1264..C1271 the first statements had scrolled off the screen (24 rows). The same statements in short cases.
for base, name in ((None, "box"), ("bare_pal", "bare COMX-35, PAL")):
    ex = {} if base is None else {"base": base, "shot_title": T}
    add("K8 KEY plain and with an argument, short: %s" % name, ["CLS", "PRINT KEY", "PRINT KEY(0)", "PRINT KEY(1)", "PRINT KEY+1"],
        "KEY investigation, the lines that scrolled off in K4: PRINT KEY, KEY(0), KEY(1), KEY+1 on a clean screen.", 40, **ex)
    add("K9 KEY assigned, short: %s" % name, ["CLS", "A=KEY", "PRINT A", "A=KEY(0)", "PRINT A", "A=KEY(1)", "PRINT A"],
        "KEY investigation, the lines that scrolled off in K5: A=KEY, A=KEY(0), A=KEY(1) at the prompt on a clean screen.", 40, **ex)
    add("K10 KEY assigned in a program, short: %s" % name, ["NEW", "10 A=KEY", "RUN", "PRINT A"],
        "KEY investigation, the first program of K7 (A=KEY, the error of the pilot) alone, then PRINT A.", 40, **ex)


# Fourth round (25/12/2026): C1272..C1277 show that `A=KEY` is accepted at the prompt and in a program (A is 0); `A=KEY(0)` and `A=KEY(1)` give ERR CODE 42, `PRINT KEY(0)` prints 0 then ERR CODE 30.
# So the ERR CODE 42 of the pilot (K3: `10 K=KEY:IF K=0 THEN 10`) comes from something else in that line: the variable K, the colon after KEY, or the IF. The parts of that line one by one.
add("K11 KEY with K and with a colon at the prompt: box", ["CLS", "K=KEY", "PRINT K", "A=KEY:PRINT A", "A=KEY:B=1", "PRINT B"],
    "KEY investigation. Is `K=KEY` (variable K) accepted? And KEY followed by a colon and another statement (A=KEY:PRINT A, A=KEY:B=1)?", 40)
add("K12 KEY in the line of the pilot, in parts: box", ["NEW", "10 K=KEY:PRINT K", "RUN", "NEW", "10 K=KEY:IF K=0 THEN 20", "20 PRINT 9", "RUN"],
    "KEY investigation. The line of the pilot (K=KEY:IF K=0 THEN 10) gave ERR CODE 42: first K=KEY:PRINT K, then K=KEY:IF K=0 THEN 20 with line 20 printing 9.", 50)
add("K13 KEY, IF on the next line: box", ["NEW", "10 K=KEY", "20 IF K=0 THEN 40", "30 PRINT 1", "40 PRINT 2", "RUN", "PRINT K"],
    "KEY investigation. The same test with the IF on its own line: 2 is printed if K is 0 and the IF is accepted.", 40)
add("K12 KEY in the line of the pilot, in parts: bare COMX-35, PAL", ["NEW", "10 K=KEY:PRINT K", "RUN", "NEW", "10 K=KEY:IF K=0 THEN 20", "20 PRINT 9", "RUN"],
    "KEY investigation. As K12 on the box.", 50, base="bare_pal", shot_title=T)


# Fifth round (25/12/2026): `IF condition THEN line-number` is not valid COMX-35 syntax (the form is THEN GOTO n), so the ERR CODE 42 of K3 and of the second half of K12/K13 is explained
# by the THEN 10 / THEN 20, not by KEY. The valid form, and a control that shows 42 without KEY.
add("K14 KEY with IF ... THEN GOTO, and a control without KEY: box", ["NEW", "10 K=KEY:IF K=0 THEN GOTO 30", "20 PRINT 1", "30 PRINT 2", "RUN", "NEW", "10 IF 1=1 THEN 20", "20 PRINT 3", "RUN"],
    "KEY investigation. K=KEY:IF K=0 THEN GOTO 30 should print 2 (KEY is 0). The control `10 IF 1=1 THEN 20` has no KEY: ERR CODE 42 at line 10 if THEN needs GOTO.", 50)


def main():
    cases = []
    for i, (t, k, w, wait, ex) in enumerate(CASES):
        c = {"id": "XK%d %s" % (i + 1, t), "machines": ["box"], "block": "B27-keys", "title": t, "description": w + " [observation: screenshot; no printer]",
             "raw_keys": k, "no_printer": True, "wait_s": wait, "screen_only": True, "covers": []}
        c.update(ex)
        cases.append(c)
    print("%d cases" % len(cases))
    if "--dry" in sys.argv:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if c.get("block") != "B27-keys"]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + cases, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    print("-> %s (%d cases)" % (PATH, len(keep) + len(cases)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
