"""Appends the cases of the COMX-35 examples (task 1 of the test suites) to tests/comx35/tests.json.

Reads the examples of the built database (read-only; nothing is written to the database), the 106 examples of the layer
COMX35_V100_core, and turns each into one case of the machine "box" (BASIC V1.00 in the expansion box, Emma 02).
The other layers (Superboard 126, F&M 37, DOS 28, expansion box 7, V1.04 5) need another ROM or a disk: not generated yet.
Cases are grouped in macro blocks (field `block`): `suite.py comx35 --export` writes one folder and one RUN_ALL.ps1 per block,
so a block is run and read on its own. Ids start with X (the example id of the database); re-running replaces them.
Names Cnnn are stable (tests/comx35/names.json); new cases get the next numbers.

  python tools/testsuite/gen_comx35_cases.py          (writes tests.json)
  python tools/testsuite/gen_comx35_cases.py --dry    (prints the blocks only)

`screen` (the expected lines) is set only when the recorded expected result is one short line of capitals and digits that the
machine can print; every other example is an observation. Programs are typed in capitals (Emma types them unshifted).
"""
import json
import os
import re
import sqlite3
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
DB = os.path.join(ROOT, "basic2basic.db")

BLOCKS = [   # (block, title, example ids)
    ("B01-functions", "Functions and constants (math, strings, MEM, TAB)",
     list(range(250, 265)) + list(range(267, 275))),
    ("B02-operators", "Operators and comparisons", list(range(276, 296))),
    ("B03-programs", "Small programs: flow, DIM, DATA/READ, RUN forms, INPUT",
     [218, 219, 220, 221, 222, 223, 236, 241, 243, 245, 246, 247, 348, 349, 350, 351, 352, 353]),
    ("B04-commands", "Direct commands and syntax fragments (screen, mode, program editing)",
     [215, 216, 217, 224, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235, 237, 238, 239, 240, 242, 244, 248, 249]),
    ("B05-hardware", "Memory, machine code, tape, sound, colour, timing (screen only; may hang or reset)",
     [225, 265, 266, 275, 296, 297, 298, 299, 300, 301, 302, 303, 304, 305, 306, 307, 308, 309, 310, 311, 312, 313]),
]
COLOUR_PROG = ["10 FOR I=1 TO 12", "20 COLOR(I)", '30 PRINT "COLOUR";I', "40 NEXT I"]
COLOUR_CASES = [   # (name, commands before RUN, what it shows): user, 18/12/2026: CTONE(1) turned the whole screen almost black; text of every colour 1-12 shows what the tone effect does
    ("CTONE off", [], "Reference: the twelve colours of COLOR(I), one line each, with the default background and no tone effect."),
    ("CTONE on", ["CTONE(1)"], "The same twelve lines after CTONE(1): in this mode the colour is a luminance of a single hue (INFERRED); do the twelve lines differ?"),
    ("CTONE on, background 5", ["CTONE(1)", "SCREEN(5)"], "CTONE(1) and a different background: SCREEN(5); is each line visible against it?"),
]
MYSTERIES = [   # (name, case fields, what it shows): the three open points of 18/12/2026 (procedure in tests/PROCEDURE.md)
    ("1a error with printer and TV (CARD P4)", dict(raw_keys=["CARD P4", "", "PRINT 1/0", 'PRINT "B2B-END"'], wait_s=20, screen_only=True), "Mystery 1: PRINT 1/0 with the printer on (CARD P4: printer and TV): does the error text reach the screen and the file?"),
    ("1b other error with the printer on", dict(raw_keys=["CARD P2", "", "GOTO 999", 'PRINT "B2B-END"'], wait_s=20, screen_only=True), "Mystery 1: GOTO 999 (ERR CODE 46) with the printer on: the machine goes on (C071) or stops like PRINT 1/0 (C114)?"),
    ("1c PRINT 1/0 and four empty lines", dict(raw_keys=["CARD P2", "", "PRINT 1/0", "", "", "", "", 'PRINT "B2B-END"'], wait_s=20, screen_only=True), "Mystery 1: PRINT 1/0 with the printer on and four empty lines after it (as after a reset)."),
    ("2a string INPUT, no printer", dict(raw_keys=["10 INPUT A$", "20 PRINT A$", "RUN", "JOHN"], no_printer=True, wait_s=15, screen_only=True), "Mystery 2: INPUT of a string with the printer off: does the program go on after JOHN?"),
    ("2b string INPUT in quotes, no printer", dict(raw_keys=["10 INPUT A$", "20 PRINT A$", "RUN", '"JOHN"'], no_printer=True, wait_s=15, screen_only=True), "Mystery 2: the same with the answer in quotes."),
    ("2c string INPUT with a prompt, no printer", dict(raw_keys=['10 INPUT "NAME";A$', "20 PRINT A$", "RUN", "JOHN"], no_printer=True, wait_s=15, screen_only=True), "Mystery 2: the example of the data (prompt NAME) with the printer off."),
    ("2d string INPUT, printer on", dict(lines=["10 INPUT A$", "20 PRINT A$"], run=["RUN", "JOHN"]), "Mystery 2: the same program with the printer on (30 s timeout if it hangs)."),
    ("4a LET with # alone", dict(raw_keys=["LET B=#F8", "PRINT B"], no_printer=True, wait_s=15, screen_only=True), "Reply of comx35 18/12/2026: LET B=#F8 on its own line: which part of the manual example gives ERR CODE 27?"),
    ("4b LET with @ alone", dict(raw_keys=["LET C=@1F3", "PRINT C"], no_printer=True, wait_s=15, screen_only=True), "Reply of comx35 18/12/2026: LET C=@1F3 on its own line."),
    ("3c PSAVE with a tape directory only", dict(raw_keys=["10 PRINT 1", "PSAVE"], no_printer=True, cassette="dir", wait_s=20, screen_only=True), "Mystery 3: 18/12/2026 PSAVE with <dirname> and <filename> restarts the machine (banner again, no tape.wav). Only <dirname>."),
    ("3d PSAVE with a tape file name only", dict(raw_keys=["10 PRINT 1", "PSAVE"], no_printer=True, cassette="file", wait_s=20, screen_only=True), "Mystery 3: only <filename> (tape.wav), no <dirname>."),
    ("3a PSAVE with a tape file", dict(raw_keys=["10 PRINT 1", "PSAVE"], no_printer=True, cassette=True, wait_s=20, screen_only=True), "Mystery 3: PSAVE with <dirname> and <filename> in the <cassette> element: no file dialog? Look in work\\emma\\data\\Comx\\b2b\\run\\<case>\\ for tape.wav."),
    ("3b DSAVE with a tape file", dict(raw_keys=["10 PRINT 1", "DSAVE"], no_printer=True, cassette=True, wait_s=20, screen_only=True), "Mystery 3: DSAVE with the same tape file."),
]
PROG_BR = ["5 GOTO 17", '8 PRINT "A"', "17 GOSUB 40", "25 END", "30 GOTO 10*A", '40 PRINT "B"', "44 RETURN"]   # irregular numbers (RENUMBER must change them), two fixed branches, one computed branch (line 30, never run)
RENUMBER_CASES = [   # (name, program, commands, what it shows). The data say: RENUMBER prints the number of COMPUTED branches that cannot be renumbered (`0 COMP BR`); the first reading (compiled branches, see RUN +) was the user's guess of 18/12/2026
    ("no branches", ["3 PRINT 1", "9 PRINT 2"], ["RENUMBER", "LIST"], "Baseline: irregular numbers, no GOTO or GOSUB: the lines become 10, 20 and the count is 0."),
    ("fixed and computed branches", PROG_BR, ["LIST", "RENUMBER", "LIST"], "Two fixed branches (GOTO 17, GOSUB 40) and one computed branch (GOTO 10*A): are the fixed targets rewritten, and is the count 1 (computed branches)?"),
    ("before and after RUN +", PROG_BR, ["LIST", "RENUMBER", "LIST", "RUN +", "LIST", "RENUMBER", "LIST"], "One session: the listing, RENUMBER, the listing, RUN + (converts the branches), the listing, RENUMBER, the listing: the count and the targets before and after the conversion."),
    ("with an argument", PROG_BR, ["RENUMBER 100", "LIST"], "RENUMBER 100: the first line and the increment are 100 (data of the form)."),
]
ERROR_PROBES = [   # (name, key lines, what it shows); capitals only
    ("plain", ["CARD P2", "", "PRINT 1/0", 'PRINT "B2B-END"'], "Printer on, a division by zero (ERR CODE 8), then the sentinel."),
    ("empty line after", ["CARD P2", "", "PRINT 1/0", "", 'PRINT "B2B-END"'], "The same with an empty line after the error."),
    ("empty line, then close", ["CARD P2", "", "PRINT 1/0", "", "CARD P1", ""], "Empty line, then the printer is switched off (CARD P1) before Emma is stopped; no sentinel: wait 15 s and take the screenshot."),
    ("no printer", ["PRINT 1/0"], "No printer card: the error text is on the screen only; wait 15 s and take the screenshot."),
]
WAIT = {225, 266, 296, 297, 298, 299, 300, 301, 302, 303, 304, 306, 307, 308, 309, 310, 311, 312, 313}   # no printer file expected: wait, then screenshot
ERRORS = {216, 224, 248}   # fragments that give ERR CODE 21 typed as they stand: with the printer on the error switches it off and eats keys, the sentinel never arrives; no printer, the text of the error is on the screen (screenshot)
RESET = {305}                      # POUT resets the emulation in the box (probe 3)
KEYS = {247: ["RUN", "7"], 353: ["RUN", "JOHN"]}   # programs that wait for an input line
INPUT_EXPECT = {247: ["7"], 353: ["JOHN"]}


def split_code(code):
    """-> (program lines, commands) from the code of an example. RUN clears the variables, so a command written before the program
    (LET A$=...) becomes a line of the program."""
    nums, before, after = [], [], []
    for l in [x.rstrip() for x in code.split("\n") if x.strip()]:
        if re.match(r"^\d+\s", l):
            nums.append(l)
        else:
            (after if nums else before).append(l)
    if nums and before:   # RUN clears the variables: a command typed before the program goes into the program, with a number below its first line
        first = int(re.match(r"\d+", nums[0]).group())
        assert first > len(before), "no room for the commands before the program"
        nums = ["%d %s" % (k, x) for k, x in enumerate(before, start=1)] + nums
        before = []
    run = before + after
    if nums and not after and not any(x.startswith("RUN") for x in run):
        run += ["RUN"]
    if not nums and not run:
        run = ["RUN"]
    return nums, run


def machine_readable(exp):
    e = (exp or "").strip()
    return bool(e) and "\n" not in e and len(e) <= 30 and not re.search(r"[a-z]", e) and not re.fullmatch(r"[\d.\- ]+ [\d.\- ]+", e)


def main():
    dry = "--dry" in sys.argv
    db = sqlite3.connect("file:%s?mode=ro" % DB, uri=True)
    rows = {r[0]: r for r in db.execute(
        """select e.id, en.name, e.title, e.code, e.expected_result from example e join entry en on en.id = e.entry_id
           join layer l on l.id = en.layer_id where l.code = 'COMX35_V100_core' and e.form_id between 500000 and 599999""")}
    ids = [i for _, _, l in BLOCKS for i in l]
    assert len(ids) == len(set(ids)), "an example is in two blocks"
    missing = sorted(set(rows) - set(ids)); unknown = sorted(set(ids) - set(rows))
    assert not unknown, "ids not in the database: %s" % unknown
    if missing:
        print("not in any block: %s" % missing)
    cases, left = [], []
    for block, btitle, bids in BLOCKS:
        for i in bids:
            _, entry, title, code, exp = rows[i]
            lines, run = split_code(code)
            if i in KEYS:
                run = KEYS[i]
            if any(x != x.upper() for x in lines + run):
                left.append((i, entry, "lower case in the code")); continue
            c = {"id": "X%d %s" % (i, entry), "machines": ["box"], "block": block, "title": "%s: %s" % (entry, title),
                 "description": "Example %d of the database (layer COMX35_V100_core), typed as it stands. Expected result recorded: %s [observation unless `screen` is set: report what the machine prints]" % (i, (exp or "none").replace("\n", " / ")),
                 "lines": lines, "run": run}
            if machine_readable(exp) and i not in KEYS:
                c["screen"] = [exp.strip()]
            if i == 216:   # GOTO to a line that does not exist: ERR CODE 46 as recorded (18/12/2026, Emma 02)
                c["covers"] = ["error:0:GOTO:E46"]
            if i in ERRORS:
                c["raw_keys"] = lines + run; c["no_printer"] = True; c["wait_s"] = 15; c["screen_only"] = True
                c.pop("lines"); c.pop("run")
            if i in WAIT:
                c["wait_s"] = 15; c["screen_only"] = True
            if i in RESET:
                c["reset"] = True
            cases.append(c)
    for k, (name, fields, why) in enumerate(MYSTERIES, start=1):
        c = {"id": "XM%d %s" % (k, name), "machines": ["box"], "block": "B09-mysteries", "title": "Mystery %s" % name, "description": why + " [observation]"}
        c.update(fields)
        cases.append(c)
    for k, (name, pre, why) in enumerate(COLOUR_CASES, start=1):
        cases.append({"id": "XC%d COLOUR: %s" % (k, name), "machines": ["box"], "block": "B07-colour", "title": "Colours 1-12: %s" % name,
                      "description": why + " [observation: screenshot only; no printer, the output is on the screen]",
                      "raw_keys": pre + COLOUR_PROG + ["RUN"], "no_printer": True, "wait_s": 15, "screen_only": True})
    for k, (name, prog, cmds, why) in enumerate(RENUMBER_CASES, start=1):
        cases.append({"id": "XR%d RENUMBER: %s" % (k, name), "machines": ["box"], "block": "B06-renumber", "title": "RENUMBER: %s" % name,
                      "description": why + " [observation]", "lines": prog, "run": cmds})
    cases.append({"id": "XR4 RUN+ without a space", "machines": ["box"], "block": "B06-renumber", "title": "RUN+ typed without a space",
                  "description": "The manual and the examples write `RUN +`; is `RUN+` accepted? No printer: if it is an error the text is on the screen (screenshot). [observation]",
                  "raw_keys": PROG_BR + ["RUN+", "LIST"], "no_printer": True, "wait_s": 15, "screen_only": True})
    for k, (name, keys, why) in enumerate(ERROR_PROBES, start=1):   # where does the text of an error go? (user, 18/12/2026: printers buffer; an empty line, then closing the channel, flushes)
        c = {"id": "XE%d %s" % (k, name), "machines": ["box"], "block": "B00-errors", "title": "Error text: %s" % name,
             "description": why + " [observation: compare printout with the screenshot; the error is PRINT 1/0, ERR CODE 8; POUT typed directly with the card on hangs the machine, 18/12/2026]", "raw_keys": keys}
        if name.endswith("close"):
            c["wait_s"] = 15; c["screen_only"] = True
        if name == "no printer":
            c["wait_s"] = 15; c["screen_only"] = True; c["no_printer"] = True
        cases.append(c)
    print("%d cases, %d left out %s" % (len(cases), len(left), left))
    for block, btitle, bids in BLOCKS + [("B06-renumber", "RENUMBER on programs with and without branches", []), ("B07-colour", "Colours 1-12 with and without CTONE", []), ("B09-mysteries", "The three open points: error with the printer on, string INPUT, tape file", []), ("B00-errors", "Where the text of an error goes", []), ("B10-retests", "Probes of B08 and B09 that gave no readable answer", []), ("B11-tape", "Tape round trip: PSAVE to PLOAD, DSAVE to DLOAD", []), ("B12-input", "INPUT with a prompt: forms of the separator", []), ("B13-tape2", "DSAVE and DLOAD of an array and of variables set in a program", [])]:
        n = [c for c in cases if c["block"] == block]
        print("  %-14s %2d cases, %2d with an expected result  (%s)" % (block, len(n), sum(1 for c in n if "screen" in c), btitle))
    if dry:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    OWN_BLOCKS = {b for b, _t, _i in BLOCKS} | {"B06-renumber", "B07-colour", "B09-mysteries"}   # a generator removes only the cases of its own blocks (rule D-0524)
    keep = [c for c in old if c.get("block") not in OWN_BLOCKS]   # XB cases belong to gen_comx35_coverage_cases.py
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + cases, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    print("-> %s (%d cases)" % (PATH, len(keep) + len(cases)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
