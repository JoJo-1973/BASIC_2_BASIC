#!/usr/bin/env python3
"""Dartmouth BASIC: run the tests of the suite on the internal GE-235 emulator (tools/emulators/ge235) and compare the result with
the observations of DTSS-Win. Results of the emulator are INFERRED (predictions), never mixed with DTSS-Win (tests/dartmouth/CHECKLIST.md).

  python3 tools/testsuite/dartmouth_emu.py run [--from T001] [--to T667] [--out LOG] [--timeout S] [--in T092=7 ...]
      runs the programs of tests/dartmouth/paste/1, 2, 3 (the files DTSS-Win gets; the first edition that has a program, as --export does)
      with the options of the validated runs (--dtss-win, timeout 20 s, 30000000 steps) and writes ONE log in the DTSS-Win log format
      (default tests/dartmouth/emulator_test/LOG_EMU_<from>_<to>.TXT). `suite.py dartmouth --compare LOG --machine V` reads it unchanged.
  python3 tools/testsuite/dartmouth_emu.py compare LOG
      compares the output of every block of LOG with the DTSS-Win observation of CHECKLIST.md: identical / different, by test;
      hangs and loops stopped by hand on DTSS-Win ([TIMEOUT] against nothing or a repeated message) are listed apart.
Nothing is written to the database, the checklist or the site.
"""
import glob
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools", "testsuite"))
sys.path.insert(0, os.path.join(ROOT, "tools", "emulators", "ge235"))


def squeeze(lines):
    out, k = [], 0
    while k < len(lines):
        j = k
        while j < len(lines) and lines[j] == lines[k]:
            j += 1
        out.append(lines[k] if j - k == 1 else "%s (x%d)" % (lines[k], j - k))
        k = j
    return " / ".join(" ".join(x.split()) for x in out) or "(nothing printed)"


def cmd_run(argv):
    import run_suite as RS
    lo = hi = out = None
    ans, opts = {}, dict(trap=False, timeout=20.0, maxsteps=30000000, outmax=100000, dtss_win=True)
    it = iter(argv)
    for a in it:
        if a == "--from":
            lo = next(it)
        elif a == "--to":
            hi = next(it)
        elif a == "--out":
            out = next(it)
        elif a == "--timeout":
            opts["timeout"] = float(next(it))
        elif a == "--in":
            k, v = next(it).split("=", 1)
            ans[k] = v.split("|")
        else:
            raise SystemExit("unknown option " + a)
    files = {}
    for ed in ("1", "2", "3"):
        for f in glob.glob(os.path.join(ROOT, "tests", "dartmouth", "paste", ed, "T[0-9][0-9][0-9]")):
            files.setdefault(os.path.basename(f), f)            # a program is run once, in the first edition that has it
    names = sorted(n for n in files if not ((lo and n < lo) or (hi and n > hi)))
    if not names:
        raise SystemExit("no test in the range")
    blocks = []
    for n in names:
        text = open(files[n], encoding="utf-8", errors="replace", newline="").read()
        try:
            blk, _ = RS.block(n, text, ans.get(n, []), runs=2 if n == "T139" else 1, **opts)
        except Exception as e:                                   # emulator failure: report it in the log, go on
            blk = "OLD %s\nRUN\n[NOT RUN: emulator error %s]\n\n" % (n, type(e).__name__)
        blocks.append(blk)
        print(n, "TIMEOUT" if "[TIMEOUT]" in blk else ("NOT RUN" if "[NOT RUN" in blk else "ok"), flush=True)
    out = out or os.path.join(ROOT, "tests", "dartmouth", "emulator_test", "LOG_EMU_%s_%s.TXT" % (names[0], names[-1]))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out + ".new", "w", encoding="utf-8", newline="") as fo:
        fo.write("".join(blocks))
    os.replace(out + ".new", out)
    print("%d blocks -> %s" % (len(names), out))


def checklist():
    dt = {}
    for l in open(os.path.join(ROOT, "tests", "dartmouth", "CHECKLIST.md"), encoding="utf-8"):
        m = re.match(r"\| (T\d{3}) \|(.*)\|\s*$", l)
        if m:
            cells = [x.strip() for x in re.split(r"(?<!\\)\|", m.group(2))]
            dt[m.group(1)] = cells[-2].replace("\\|", "|")
    return dt


def cmd_compare(argv):
    import suite
    if not argv:
        raise SystemExit("compare LOG")
    be = suite.load_backend("dartmouth", False)
    cases = suite.paste_source("dartmouth", be)
    text = open(argv[0], encoding="utf-8", errors="replace").read()
    dt = checklist()
    got = {}
    for m in "123":
        sel, _ = be.paste_cases(cases, m)
        by = {c["id"]: c["file"] for c in sel}
        for k, (g, e, l) in be.paste_compare(sel, m, [(argv[0], text)]).items():
            if k in by:
                got[by[k]] = squeeze(g)
    for n, o in re.findall(r"OLD (T\d{3})\nRUN\n[^\n]*\n\n(?:.*\n)*?\[NOT RUN: ([^\]]*)\]", text):
        got[n] = "[NOT RUN]"
    same, diff, hang, miss = [], [], [], []
    for n in sorted(got):
        o = dt.get(n)
        if o is None:
            miss.append(n)
        elif got[n] == o:
            same.append(n)
        elif "[TIMEOUT]" in got[n] and ("hangs" in o or "OVERFLOW" in o or "INCORRECT" in o or o == "(nothing printed)"):
            hang.append(n)
        else:
            diff.append(n)
    print("emulator log %s: %d tests; identical %d, different %d, hangs/loops %d, not in the checklist %d"
          % (os.path.basename(argv[0]), len(got), len(same), len(diff), len(hang), len(miss)))
    for n in diff:
        print("DIFFERENT %s\n  DTSS-Win: %s\n  emulator: %s" % (n, dt[n][:160], got[n][:160]))
    if hang:
        print("hangs/loops (equivalent, not comparable): " + " ".join(hang))
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("run", "compare"):
        raise SystemExit(__doc__)
    sys.exit((cmd_run if sys.argv[1] == "run" else cmd_compare)(sys.argv[2:]) or 0)
