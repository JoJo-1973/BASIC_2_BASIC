"""Builds a batch of test programs for DTSS-Win from the unverified examples of data/dartmouth.py.

Usage:  python tools/dartmouth/make_tests.py [outdir]      (default: tools/dartmouth/tests)
Writes in outdir: one file per example (T001, T002...: upper case, 6 characters, no extension, to be loaded with OLD),
RUN.TXT (the commands to paste: OLD Tnnn / RUN for each test, with a PRINT-free separator), INDEX.CSV
(name, edition, entry, title, expected, description). Only examples of editions 1-3 (the compiler of Feb 1965
cannot run 4th edition or Card BASIC programs). Examples already verified are left out.
Compare: paste the terminal output next to INDEX.CSV; the expected column is empty where the example has none.
"""
import csv, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "data"))
import dartmouth as d

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "tests")
os.makedirs(out, exist_ok=True)
rows, cmds, n, seen = [], [], 0, set()
for ed, dct in ((1, d.EXAMPLES_1), (2, d.EXAMPLES_2), (3, d.EXAMPLES_3)):
    for entry, xs in dct.items():
        for x in xs:
            if x["verified"] or x["code"] in seen:
                continue
            seen.add(x["code"])
            n += 1
            name = "T%03d" % n
            code = x["code"].replace("↑", "^")
            with open(os.path.join(out, name), "w", newline="") as f:
                f.write("\r\n".join(code.split("\n")) + "\r\n")
            cmds.append("OLD %s\r\nRUN\r\n" % name)
            rows.append([name, ed, entry, x["title"], x["expected"] or "", x["description"] or ""])
with open(os.path.join(out, "RUN.TXT"), "w", newline="") as f:
    f.write("".join(cmds))
with open(os.path.join(out, "INDEX.CSV"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["name", "edition", "entry", "title", "expected", "description"])
    w.writerows(rows)
print(n, "tests in", out)
