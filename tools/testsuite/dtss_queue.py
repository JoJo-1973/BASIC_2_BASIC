"""Prepares a DTSS-Win batch: a work folder with a copy of the files that start DTSS.EXE and the programs of the batch, and QUEUE.csv.
Not part of suite.py; reads tests.json, writes only the work folder, tests/dartmouth/paste/3/ (archive of the programs, as for T001..T667)
and tests/dartmouth/names.json (new names Tnnn, never reused).

  python tools/testsuite/dtss_queue.py <batch> [--block Z-rulet[,Z-ge235]]

Work folder: tools/emulators/external/DTSS-Win-work/<batch>/ (DTSS.EXE, *.TRU, BAS*, ALG*, LIB, TEACH, MYCAT copied from
tools/emulators/external/DTSS-Win/, the pdf files left out; the programs of the batch; QUEUE.csv = name,inputs with the answers
of an INPUT program separated by |). The programs run in the folder of DTSS.EXE (user rule 2026-12-30). Run it with
tests/dartmouth/RUN_DTSS.ps1 -Dtss <work folder>. Originals are never deleted.
"""
import csv
import json
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools", "testsuite"))
from backends.dartmouth import Backend   # noqa: E402


def main(argv):
    batch = argv[0]
    blocks = (argv[argv.index("--block") + 1] if "--block" in argv else "Z-rulet").split(",")
    cases = [c for c in json.load(open(os.path.join(ROOT, "tests", "dartmouth", "tests.json"), encoding="utf-8")) if c.get("block") in blocks]
    b = Backend(ROOT)
    sel, skipped = b.paste_cases(cases, "3")
    files = b.paste_batches(sel, "3", 1)
    b.paste_names_save()
    by_name = {c["file"]: c for c in sel}
    base = os.path.join(ROOT, "tools", "emulators", "external", "DTSS-Win")
    work = os.path.join(ROOT, "tools", "emulators", "external", "DTSS-Win-work", batch)
    os.makedirs(work, exist_ok=True)
    for f in os.listdir(base):
        s = os.path.join(base, f)
        if f.lower().endswith(".pdf") or f.upper().startswith("LOG_"):
            continue
        if os.path.isdir(s):
            shutil.copytree(s, os.path.join(work, f), dirs_exist_ok=True)
        elif not (f[0] in "TB" and f[1:].isdigit()):
            shutil.copy2(s, os.path.join(work, f))
    arch = os.path.join(ROOT, "tests", "dartmouth", "paste", "3")
    rows = []
    for fname, ids, data in files:
        open(os.path.join(work, fname), "wb").write(data)
        if not os.path.exists(os.path.join(arch, fname)):
            open(os.path.join(arch, fname), "wb").write(data)
        rows.append((fname, "|".join(x if x else "<ENTER>" for x in by_name[fname].get("inputs", []))))   # an empty answer is <ENTER>
    with open(os.path.join(work, "QUEUE.csv"), "w", newline="", encoding="ascii") as fh:
        w = csv.writer(fh, lineterminator="\r\n")
        w.writerow(["name", "inputs"])
        w.writerows(rows)
    print("%d programs in %s, %d with answers; skipped %d: %s" % (len(rows), work, sum(1 for r in rows if r[1]), len(skipped), skipped[:3]))
    print("first %s last %s" % (rows[0][0], rows[-1][0]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
