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
     [218, 219, 220, 221, 222, 223, 236, 241, 243, 245, 246, 247, 348, 349, 350, 351, 352, 353, 354]),
    ("B04-commands", "Direct commands and syntax fragments (screen, mode, program editing)",
     [215, 216, 217, 224, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235, 237, 238, 239, 240, 242, 244, 248, 249]),
    ("B05-hardware", "Memory, machine code, tape, sound, colour, timing (screen only; may hang or reset)",
     [225, 265, 266, 275, 296, 297, 298, 299, 300, 301, 302, 303, 304, 305, 306, 307, 308, 309, 310, 311, 312, 313]),
]
PROG_BR = ["10 GOTO 30", '20 PRINT "A"', "30 GOSUB 50", "40 END", '50 PRINT "B"', "60 RETURN"]
RENUMBER_CASES = [   # (name, program, commands, what it shows): user, 18/12/2026: the message `0 COMP BR` of RENUMBER may mean 0 compiled branches (see RUN +)
    ("no branches", ["10 PRINT 1", "20 PRINT 2"], ["RENUMBER", "LIST"], "Baseline: RENUMBER on a program with no GOTO or GOSUB (B04 gave `0 COMP BR`)."),
    ("two branches", PROG_BR, ["RENUMBER", "LIST"], "RENUMBER on a program with a GOTO and a GOSUB: does the count change (2 COMP BR?) and are the targets rewritten in the listing?"),
    ("after RUN +", PROG_BR, ["RUN +", "RENUMBER", "LIST"], "RUN + converts the branches first; then RENUMBER: the count after the conversion."),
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
            if i in ERRORS:
                c["raw_keys"] = lines + run; c["no_printer"] = True; c["wait_s"] = 15; c["screen_only"] = True
                c.pop("lines"); c.pop("run")
            if i in WAIT:
                c["wait_s"] = 15; c["screen_only"] = True
            if i in RESET:
                c["reset"] = True
            cases.append(c)
    for k, (name, prog, cmds, why) in enumerate(RENUMBER_CASES, start=1):
        cases.append({"id": "XR%d RENUMBER: %s" % (k, name), "machines": ["box"], "block": "B06-renumber", "title": "RENUMBER: %s" % name,
                      "description": why + " [observation]", "lines": prog, "run": cmds})
    for k, (name, keys, why) in enumerate(ERROR_PROBES, start=1):   # where does the text of an error go? (user, 18/12/2026: printers buffer; an empty line, then closing the channel, flushes)
        c = {"id": "XE%d %s" % (k, name), "machines": ["box"], "block": "B00-errors", "title": "Error text: %s" % name,
             "description": why + " [observation: compare printout with the screenshot; the error is PRINT 1/0, ERR CODE 8; POUT typed directly with the card on hangs the machine, 18/12/2026]", "raw_keys": keys}
        if name.endswith("close"):
            c["wait_s"] = 15; c["screen_only"] = True
        if name == "no printer":
            c["wait_s"] = 15; c["screen_only"] = True; c["no_printer"] = True
        cases.append(c)
    print("%d cases, %d left out %s" % (len(cases), len(left), left))
    for block, btitle, bids in BLOCKS + [("B06-renumber", "RENUMBER on programs with and without branches", []), ("B00-errors", "Where the text of an error goes", [])]:
        n = [c for c in cases if c["block"] == block]
        print("  %-14s %2d cases, %2d with an expected result  (%s)" % (block, len(n), sum(1 for c in n if "screen" in c), btitle))
    if dry:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not c["id"].startswith("X")]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + cases, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    print("-> %s (%d cases)" % (PATH, len(keep) + len(cases)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
