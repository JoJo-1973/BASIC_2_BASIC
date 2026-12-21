"""suite.py - common driver of the BASIC test suites (one procedure for every dialect; only the backend changes).

Usage (from anywhere):
    python tools/testsuite/suite.py <dialect> --examples [--report FILE]   run the EXAMPLES of data/<dialect>.py
    python tools/testsuite/suite.py <dialect> --tests [FILE] [--report F]  run tests/<dialect>/tests.json (or FILE)
    python tools/testsuite/suite.py <dialect> --export DIR                 files + checklist for a reference emulator
    python tools/testsuite/suite.py <dialect> --export [DIR] --machine V [--batch N]   backends with paste = True (Apple I): text batches to paste
    python tools/testsuite/suite.py <dialect> --compare TRANSCRIPT... --machine V      compare what the emulator printed with the expected
    python tools/testsuite/suite.py <dialect> --sheet [DIR] [--only cases|examples]   manual backends: sheet to do by hand
    python tools/testsuite/suite.py <dialect> --results FILE [--report F]  manual backends: what was observed vs expected
    python tools/testsuite/suite.py <dialect> --demo

Outcome of every example: OK / DIFFERENCE / NO EXPECTATION (free text, the result is shown) / NOT TESTABLE (reason) /
MANUAL (a syntax form, nothing to run). Outcome of every case: PASS / FAIL / INFO (observation) / SKIP. Everything the suite finds stays INFERRED: the user sets `verified`.
Nothing is ever written to the database or to data/*.py: the suite only reads and reports.

Test file (JSON), a list of cases:
    {"id": "or-bitwise", "lines": ["10 PRINT 85 OR 170", "RUN"], "screen": ["255"], "report": "0/10",
     "after": "other-case-id", "keys": "42\\n", "note": "free text"}
  lines   typed one after the other (a line starting with a number goes into the program)
  screen  expected lines of the upper screen after the last line (trailing blanks ignored); report  "e/line"
  after   id of a case whose lines are run first, in the same machine (state that carries over, e.g. CONTINUE)
  keys    key presses injected while the last line runs (only backends with supports_keys)
  machine machine variant of the backend (one of Backend.machines, e.g. "1K" on the ZX80); default: the first
  machines list of variants: the case runs once on each (Apple I: the versions "C", "D", "H", "N")
  status  expected status of the last line when it is not "OK" (e.g. "SYNTAX")
  source  where the expectation comes from (data/<dialect>.py: FEATURES, ERRORS, ENTRY_ERRORS ...)
  A case with none of screen/report/status is an OBSERVATION: the result is printed for a person to read.
Examples that depend on the previous one: tests/<dialect>/examples_context.json, {"CONTINUE #2": "CONTINUE #1"}.
Key presses for examples that wait for input (taken from the description of the example): tests/<dialect>/examples_keys.json,
{"INPUT #1": "21\n"}.

Manual backends (backend.manual = True, e.g. FX-700P: no emulator): the cases and the examples with an expected result are
exported by --sheet as SHEET.md (printable) and SHEET.csv (id, steps, keys, expected, how to read, empty columns observed /
where / note); --results reads the filled CSV (or a JSON list of {id, observed, where, note}) and gives OK / DIFFERENCE /
OBSERVED (no expected result) / NOT RUN, by origin of the result (simulator, real machine, other). A case may carry
"kind": "instrument" (needs more than the keyboard), "topic", "title", "read" (how to read the display), "needs", "note",
"expected" (text; successive displays separated by " | ", an empty display "(empty)", an error "error N"; absent = observation)
and "covers" (examples it replaces in the sheet). Only the real machine can lead the user to set `verified`.

Comparison with a reference emulator (--export DIR): tests/<dialect>/reference.json lists what to compare, each item
{"id": "NEXT #2"} (an example) or {"id": "err4-dim-1k"} (a case), optional "note". For each item the program lines are
written as a file the reference emulator loads (backend.export_program, when the backend has it) and DIR/CHECKLIST.md gets
one row: file to load, lines to type after loading, keys, our result, a column for the reference emulator (empty, or the
"done" text of the item when the user has already reported it, e.g. {"id": "NEXT #2", "done": "same (29/11/2026)"}).

Paste export (backend.paste = True: Apple I / POM1, which loads no files; Dartmouth / DTSS-Win, paste_only: files to load with OLD): --export writes, for one version (--machine, default
every version, one folder each), the cases of tests.json that have a screen expected as text batches (N cases per file,
default 12) and DIR/INDEX.md (Dartmouth: backend.paste_from_examples, the examples of the data instead of tests.json, one file per
example, no batches); every case starts with the marker line PRINT "== ID". The user pastes a file, copies the whole
screen into a transcript file; --compare reads the transcripts and gives PASS / FAIL per case. Cases that crash our emulator,
that depend on another case or that are observations are not exported (listed in INDEX.md). Results INFERRED: the user sets `verified`.

Adding a dialect: write tools/testsuite/backends/<dialect>.py following the contract in backends/zx80.py and add a row to
BACKENDS below. Do not copy this file.
"""
import csv
import importlib
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)

BACKENDS = {"zx80": "backends.zx80", "apple1": "backends.apple1", "fx700p": "backends.fx700p",
            "dartmouth": "backends.dartmouth", "comx35": "backends.comx35"}


def load_backend(dialect, runnable=True):
    if dialect not in BACKENDS:
        raise SystemExit("no backend for %r (known: %s)" % (dialect, ", ".join(sorted(BACKENDS))))
    backend = importlib.import_module(BACKENDS[dialect]).Backend(ROOT)
    if runnable and getattr(backend, "paste_only", False):
        raise SystemExit("%s has no emulator here: --export writes the files to run by hand, --compare reads what was "
                         "observed (tests/PROCEDURE.md, \"Paste export\")." % dialect)
    if runnable and getattr(backend, "manual", False):
        raise SystemExit("%s is a manual backend: nothing runs here. Use --sheet DIR to export the sheet and --results FILE "
                         "to read back what was observed (tests/PROCEDURE.md)." % dialect)
    return backend


def load_examples(dialect, backend=None):
    """{(machine, key): example}. One set (machine None) from EXAMPLES, or, when the backend has example_layers, one set
    per machine from its stack of layers [(EXAMPLES_x, ENTRIES_x) ...]: for every entry, the examples of the most specific
    layer that has some; an entry removed by a layer (remove=True in ENTRIES_x) loses the examples inherited from below."""
    path = os.path.join(ROOT, "data", getattr(backend, "data_file", dialect) + ".py")
    src = open(path, encoding="utf-8").read().split("if __name__")[0]
    g = {"__file__": path}   # some data files read __file__ before their main guard
    exec(compile(src, path, "exec"), g)
    layers = getattr(backend, "example_layers", None)
    sets = ([(None, [("EXAMPLES", None)])] if not layers else [(m, layers[m]) for m in backend.machines])
    out = {}
    for machine, stack in sets:
        merged = {}
        for examples_var, entries_var in stack:
            for e in (g.get(entries_var) or []) if entries_var else []:
                if e and e.get("remove"):
                    merged.pop(e["name"], None)
            merged.update(g[examples_var])
        for entry, items in merged.items():
            for k, ex in enumerate(items, start=1):
                out[(machine, "%s%s #%d" % ("%s: " % machine if machine else "", entry, k))] = ex
    extra = getattr(backend, "extra_examples", None)
    if extra:
        for entry, items in extra(g).items():
            for k, ex in enumerate(items, start=1):
                out[(None, "%s #%d" % (entry, k))] = ex
    return out


def load_json(path, default):
    return json.load(open(path, encoding="utf-8")) if os.path.exists(path) else default


def screen_of(backend, result):
    lines, report = backend.split_screen(result)
    return [x.rstrip() for x in lines], report.strip()


def run(backend, lines, keys=None, max_steps=None, machine=None):
    extra = {"machine": machine} if machine else {}
    if max_steps:
        extra["max_steps"] = max_steps
    return backend.run_case(lines, keys=keys, **extra)


def describe(backend, results):
    out = []
    for r in results:
        if r["status"] != "OK":
            out.append("  %-40s -> %s" % (r["text"], r["status"]))
        elif r["kind"] != "PROGRAM LINE":
            lines, report = screen_of(backend, r)
            out.append("  %-40s -> %s   [report %s]" % (r["text"], " | ".join(x for x in lines if x) or "(empty screen)", report))
    return "\n".join(out)


def compare(want_screen, want_report, backend, results, want_status=None):
    """None if the last result matches, else a text. want_* may be None."""
    last = results[-1]
    if want_status is not None and want_status != "OK":
        if last["status"] != want_status:
            return "status %s at %r, expected %s" % (last["status"], last.get("text"), want_status)
        if want_screen is None or "screen" not in last:
            return None
    elif last["status"] != "OK":
        return "status %s at %r" % (last["status"], last.get("text"))
    lines, report = screen_of(backend, last)
    while lines and lines[-1] == "":
        lines.pop()
    problems = []
    if want_screen is not None:
        want = [x.rstrip() for x in want_screen]
        ell = bool(want) and want[-1] == "…"
        if ell:
            want.pop()
        while want and want[-1] == "":
            want.pop()
        got = lines[:len(want)] if ell else lines
        if got != want:
            problems.append("screen %r, expected %r" % (lines[:30], want))
    if want_report is not None and report != want_report:
        problems.append("report %r, expected %r" % (report, want_report))
    return "; ".join(problems) or None


def parse_expected(text):
    """Machine-readable expectation from the free text of an example, or None: lines of the screen and, as last line,
    an optional report 'e/line'. Prose (anything with a space and a lowercase word) is not machine readable."""
    if not text:
        return None
    lines = text.split("\n")
    report = None
    if re.fullmatch(r"\d+/-?\d+", lines[-1].strip()):
        report = lines.pop().strip()
    if any(re.search(r"[a-z]{2,}", x) or x.endswith(".") or re.fullmatch(r"\d+/-?\d+", x.strip()) for x in lines):
        return None
    return lines, report


def example_outcome(backend, ex, prefix, keys=None, machine=None):
    """-> (outcome, detail, results)"""
    if ex.get("manual") and not ex.get("expected"):
        return "MANUAL", ex["code"], []
    lines = [x for x in ex["code"].split("\n") if x.strip()]
    if lines[-1].lstrip()[:1].isdigit():
        lines.append("RUN")
    if keys and not backend.supports_keys:
        keys = None
    results = run(backend, prefix + lines, keys=keys, machine=machine)
    last = results[-1]
    if last["status"] in ("WAITING FOR A KEY", "TIMEOUT"):
        return "NOT TESTABLE", "needs " + ("a key press" if "KEY" in last["status"] else "an external device"), results
    want = parse_expected(ex.get("expected"))
    if last["status"] == "CRASH":          # the run happened: the interpreter crashed
        if want is None:
            return "NO EXPECTATION", "status CRASH", results
        return "DIFFERENCE", "status CRASH at %r" % last.get("text"), results
    if last["status"] != "OK":
        return "NOT TESTABLE", last["status"], results
    if want is None:
        return "NO EXPECTATION", "", results
    bad = compare(want[0], want[1], backend, results)
    return ("OK", "", results) if bad is None else ("DIFFERENCE", bad, results)


def cmd_examples(dialect, report_path):
    backend = load_backend(dialect)
    ctx = load_json(os.path.join(ROOT, "tests", dialect, "examples_context.json"), {})
    keys = load_json(os.path.join(ROOT, "tests", dialect, "examples_keys.json"), {})
    codes, rows, counts = {}, [], {}
    for (machine, key), ex in load_examples(dialect, backend).items():
        lines = [x for x in ex["code"].split("\n") if x.strip()]
        if lines and lines[-1].lstrip()[:1].isdigit():
            lines.append("RUN")
        prefix = codes.get(ctx.get(key), []) if key in ctx else []
        codes[key] = prefix + lines
        outcome, detail, results = example_outcome(backend, ex, prefix, keys.get(key), machine)
        counts[outcome] = counts.get(outcome, 0) + 1
        rows.append((key, ex["title"], outcome, detail, ex.get("expected"), describe(backend, results)))
    out = []
    for key, title, outcome, detail, expected, got in rows:
        out.append("[%s] %s  %s%s" % (outcome, key, title, ("  - " + detail) if detail else ""))
        if outcome in ("DIFFERENCE", "NO EXPECTATION", "NOT TESTABLE"):
            out.append("    expected: %s" % (expected,))
            out.append(got.replace("  ", "    ", 1) if got else "    (nothing run)")
    out.append("")
    out.append("SUMMARY %s: %s" % (dialect, ", ".join("%s %d" % (k, v) for k, v in sorted(counts.items()))))
    text = "\n".join(out)
    print(text)
    if report_path:
        open(report_path, "w", encoding="utf-8").write(text + "\n")
    return 0


def cmd_tests(dialect, path, report_path=None):
    backend = load_backend(dialect)
    path = path or os.path.join(ROOT, "tests", dialect, "tests.json")
    cases = json.load(open(path, encoding="utf-8"))
    byid = {c["id"]: c for c in cases}
    machines = getattr(backend, "machines", ())

    def full_lines(c):
        return (full_lines(byid[c["after"]]) if c.get("after") else []) + c["lines"]

    out, counts = [], {}
    runs = []
    for c in cases:
        for m in (c.get("machines") or [c.get("machine")]):
            runs.append((c, m))
    for c, m in runs:
        label = c["id"] + (" [%s]" % m if c.get("machines") else "")
        if c.get("keys") and not backend.supports_keys:
            outcome, why = "SKIP", "backend cannot inject keys"
        elif m and m not in machines:
            outcome, why = "SKIP", "backend has no machine %r" % m
        else:
            results = run(backend, full_lines(c), keys=c.get("keys"), max_steps=c.get("max_steps"), machine=m)
            if all(c.get(k) is None for k in ("screen", "report", "status")):
                outcome, why = "INFO", None
            else:
                why = compare(c.get("screen"), c.get("report"), backend, results, c.get("status"))
                outcome = "PASS" if why is None else "FAIL"
        counts[outcome] = counts.get(outcome, 0) + 1
        out.append("%s %s%s" % (outcome, label, "" if why is None else ": " + why))
        if outcome in ("INFO", "FAIL"):
            last = results[-1]
            if last["status"] == "OK":
                lines, report = screen_of(backend, last)
                while lines and lines[-1] == "":
                    lines.pop()
                out.append("    got: %s   [report %s]" % (" | ".join(lines) or "(empty screen)", report))
            else:
                out.append("    got: status %s at %r" % (last["status"], last.get("text")))
            if c.get("source"):
                out.append("    source: %s" % c["source"])
    out.append("")
    out.append("SUMMARY %s tests: %d cases, %d runs, %s" % (dialect, len(cases), len(runs),
                                                          ", ".join("%s %d" % kv for kv in sorted(counts.items()))))
    text = "\n".join(out)
    print(text)
    if report_path:
        open(report_path, "w", encoding="utf-8").write(text + "\n")
    return 1 if counts.get("FAIL") else 0


def paste_source(dialect, backend):
    """The cases to paste: tests.json, or (backend.paste_from_examples) the examples of data/<dialect>.py as cases
    {id: key, machines: [machine], lines, title, description, verified, screen (when expected is not empty)}."""
    if not getattr(backend, "paste_from_examples", False):
        return load_json(os.path.join(ROOT, "tests", dialect, "tests.json"), [])
    out = []
    for (m, key), ex in load_examples(dialect, backend).items():
        c = {"id": key, "machines": [m], "lines": [x for x in ex["code"].split("\n") if x.strip()], "title": ex["title"],
             "description": ex.get("description"), "verified": bool(ex.get("verified"))}
        if (ex.get("expected") or "").strip():
            c["screen"] = ex["expected"].split("\n")
        out.append(c)
    extra = load_json(os.path.join(ROOT, "tests", dialect, "tests.json"), [])     # cases (errors ...): one program each
    return out + [dict(c, machines=c.get("machines") or [c.get("machine") or backend.machines[0]], verified=False,
                       lines=c["lines"]) for c in extra]


def paste_options(backend, rest):
    machine = rest[rest.index("--machine") + 1] if "--machine" in rest else None
    n = int(rest[rest.index("--batch") + 1]) if "--batch" in rest else 12
    pos = [x for k, x in enumerate(rest) if not x.startswith("--") and (k == 0 or rest[k - 1] not in ("--machine", "--batch", "--report"))]
    if machine and machine not in backend.machines:
        raise SystemExit("--machine: one of %s" % ", ".join(backend.machines))
    return machine, n, pos


def cmd_paste_export(dialect, rest):
    backend = load_backend(dialect, False)
    machine, n, pos = paste_options(backend, rest)
    outdir = pos[0] if pos else os.path.join(ROOT, "tests", dialect, "paste")
    cases = paste_source(dialect, backend)
    out = ["# Paste export: %s" % dialect, "",
           "Generated by `python tools/testsuite/suite.py %s --export`. Run what the files hold in the reference emulator "
           "(Apple I: POM1, enter BASIC, paste ONE file at a time; Dartmouth: DTSS-Win, load each file with OLD and RUN it), copy the "
           "whole screen text into a transcript file (a long batch scrolls off the screen: `--batch 4`), then "
           "`python tools/testsuite/suite.py %s --compare TRANSCRIPT... [--machine V]`. Expected results are INFERRED "
           "(Apple I: from our emulator; Dartmouth: from the manuals); only the user sets `verified`." % (dialect, dialect), ""]
    for m in ([machine] if machine else list(backend.machines)):
        sel, skipped = backend.paste_cases(cases, m)
        d = os.path.join(outdir, m)
        os.makedirs(d, exist_ok=True)
        out += ["## Version %s: %d cases" % (m, len(sel)), "", "| File | Cases |", "|---|---|"]
        for fname, ids, text in backend.paste_batches(sel, m, n):
            os.makedirs(os.path.dirname(os.path.join(d, fname)), exist_ok=True)   # a backend may group files in sub-folders (COMX-35: one folder per block)
            if isinstance(text, bytes):
                open(os.path.join(d, fname), "wb").write(text)
            else:
                open(os.path.join(d, fname), "w", newline="\n", encoding="ascii").write(text)
            out.append("| `%s/%s` | %s |" % (m, fname, " ".join(ids)))
        if hasattr(backend, "paste_index"):
            out += backend.paste_index(sel, m)
        out += ["", "Not exported: " + ("; ".join("%s (%s)" % x for x in skipped) or "none"), ""]
        print("%s: %d cases exported, %d left out" % (m, len(sel), len(skipped)))
    if hasattr(backend, "paste_names_save"):
        backend.paste_names_save()
    open(os.path.join(outdir, "INDEX.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("-> %s" % outdir)
    return 0


def cmd_paste_compare(dialect, rest):
    backend = load_backend(dialect, False)
    machine, n, files = paste_options(backend, rest)
    if not files or (not machine and getattr(backend, "compare_needs_machine", True)):
        raise SystemExit("--compare TRANSCRIPT... --machine V")
    cases = paste_source(dialect, backend)
    sel, _ = backend.paste_cases(cases, machine)
    import glob                                 # PowerShell does not expand *.transcript for us
    expanded = []
    for f in files:
        hits = sorted(glob.glob(f)) if any(ch in f for ch in "*?[") else [f]
        expanded += hits
    files = expanded
    if not files:
        raise SystemExit("no transcript file found")
    texts = [(f, open(f, encoding="utf-8", errors="replace").read()) for f in files]
    found = backend.paste_compare(sel, machine, texts)
    known = {c["id"] for c in sel}
    match = getattr(backend, "paste_match", lambda got, exp: got == exp)
    counts = {}
    rows = []                                   # (name, id, what, expected, observed, outcome) for --report
    byid = {c["id"]: c for c in sel}

    def squeeze(lines):
        """Consecutive identical lines as `line (xN)`; the lines joined with " / "."""
        out, k = [], 0
        while k < len(lines):
            j = k
            while j < len(lines) and lines[j] == lines[k]:
                j += 1
            out.append(lines[k] if j - k == 1 else "%s (x%d)" % (lines[k], j - k))
            k = j
        return " / ".join(" ".join(x.split()) for x in out) or "(nothing printed)"

    def note(kind, text, tid=None, got=None, exp=None):
        counts[kind] = counts.get(kind, 0) + 1
        print(text)
        if tid is not None:
            c = byid.get(tid, {})
            rows.append((c.get("file", ""), tid, c.get("title", ""), squeeze(exp) if exp is not None else "(observation)", squeeze(got), kind))

    for tid, (got, exp, label) in found.items():
        if tid not in known:
            note("UNKNOWN", "?    %s: not in the export%s" % (label, " for version %s" % machine if machine else ""))
        elif exp is not None and not match(got, exp) and getattr(backend, "not_testable", None) and backend.not_testable(byid[tid]):
            note("NOT TESTABLE", "NOT TESTABLE %s (%s): %s" % (tid, backend.not_testable(byid[tid]), got), tid, got, exp)
        elif exp is None:
            note("OBSERVED", "OBSERVED %s (no expected result): %s" % (tid, got), tid, got, exp)
        elif match(got, exp):
            note("PASS", "PASS %s" % tid, tid, got, exp)
        elif [" ".join(x.split()) for x in got] == [" ".join(x.split()) for x in exp]:
            note("FAIL", "FAIL %s (only the spacing differs)\n  expected: %s\n  got:      %s" % (tid, exp, got), tid, got, exp)
        else:
            note("FAIL", "FAIL %s\n  expected: %s\n  got:      %s" % (tid, exp, got), tid, got, exp)
    missing = [c["id"] for c in sel if c["id"] not in found]
    report = rest[rest.index("--report") + 1] if "--report" in rest else None
    if report:
        order = {c["id"]: k for k, c in enumerate(sel)}
        rows += [(c.get("file", ""), c["id"], c.get("title", ""), squeeze(c.get("screen")) if c.get("screen") is not None else "(observation)", "-", "NOT RUN")
                 for c in sel if c["id"] in missing]
        rows.sort(key=lambda r: order.get(r[1], 10**6))
        cell = lambda t: str(t).replace("|", "\\|")
        md = ["# Checklist: %s%s" % (dialect, " " + machine if machine else ""), "",
              "Generated by `python tools/testsuite/suite.py %s --compare ... --report` from the logs: %s." % (dialect, ", ".join(os.path.basename(f) for f in files)),
              "Expected = written by Claude (INFERRED). Observed = what the reference emulator printed (lines joined with ` / `, blanks collapsed, "
              "identical consecutive lines as `(xN)`). Only the user sets `verified`.", "",
              "SUMMARY: " + ", ".join("%s %d" % kv for kv in sorted(counts.items())), "",
              "| Name | Id | What | Expected | Observed | Outcome |", "|---|---|---|---|---|---|"]
        md += ["| %s |" % " | ".join(cell(x) for x in r) for r in rows]
        open(report, "w", encoding="utf-8").write("\n".join(md) + "\n")
        print("report -> %s" % report)
    print("\nSUMMARY %s%s: %s%s" % (dialect, " " + machine if machine else "",
          ", ".join("%s %d" % kv for kv in sorted(counts.items())) or "nothing found",
          ("; NOT IN THE TRANSCRIPTS %d: %s" % (len(missing), " ".join(missing))) if missing else ""))
    return 1 if counts.get("FAIL") else 0


def cmd_export(dialect, outdir):
    backend = load_backend(dialect)
    items = json.load(open(os.path.join(ROOT, "tests", dialect, "reference.json"), encoding="utf-8"))
    cases = {c["id"]: c for c in load_json(os.path.join(ROOT, "tests", dialect, "tests.json"), [])}
    examples = {key: (m, ex) for (m, key), ex in load_examples(dialect, backend).items()}
    ex_keys = load_json(os.path.join(ROOT, "tests", dialect, "examples_keys.json"), {})
    os.makedirs(outdir, exist_ok=True)

    def full_lines(c):
        return (full_lines(cases[c["after"]]) if c.get("after") else []) + c["lines"]

    ctx = load_json(os.path.join(ROOT, "tests", dialect, "examples_context.json"), {})

    def example_lines(key):
        """The lines of an example, after those of the example it depends on (examples_context.json)."""
        lines = [x for x in examples[key][1]["code"].split("\n") if x.strip()]
        if lines and lines[-1].lstrip()[:1].isdigit():
            lines.append("RUN")
        return (example_lines(ctx[key]) if key in ctx else []) + lines

    rows = []
    for item in items:
        key = item["id"]
        if key in cases:
            c = cases[key]
            machine = item.get("machine") or c.get("machine") or (c.get("machines") or [None])[0]
            lines, keys, title, steps = full_lines(c), c.get("keys"), c.get("source", ""), c.get("max_steps")
        elif key in examples:
            machine, ex = examples[key]
            lines = example_lines(key)
            keys, title, steps = ex_keys.get(key), ex["title"], None
        else:
            raise SystemExit("reference.json: unknown id %r" % key)
        prog = [x for x in lines if x.lstrip()[:1].isdigit()]
        typed = [x for x in lines if not x.lstrip()[:1].isdigit()]
        fname, data = "", None
        if prog and hasattr(backend, "export_program"):
            try:
                data, ext = backend.export_program(prog, machine)
            except ValueError:      # a line the machine refuses (e.g. a line number out of range): it is typed, not loaded
                data = None
        if prog and data is not None and hasattr(backend, "export_program"):
            fname = re.sub(r"[^A-Za-z0-9]+", "_", key).strip("_") + ext
            open(os.path.join(outdir, fname), "wb").write(data)
            if hasattr(backend, "check_export"):
                got = backend.check_export(data, machine)
                want = [x for x in got if x.strip()] if got else None
                if not want or len(want) < min(len(prog), 20):
                    raise SystemExit("%s: the exported file does not list back: %r" % (fname, got))
        else:
            typed = lines
        results = run(backend, lines, keys=keys, machine=machine, max_steps=steps)
        last = results[-1]
        if last["status"] == "OK":
            shown, report = screen_of(backend, last)
            while shown and shown[-1] == "":
                shown.pop()
            if len(shown) > 6:
                shown = shown[:2] + ["... (%d lines) ..." % (len(shown) - 4)] + shown[-2:]
            ours = " / ".join(x.strip() for x in shown) or "(empty screen)"
            ours += "  [report %s]" % (report or "none")
        else:
            ours = "status %s at %r" % (last["status"], last.get("text"))
        rows.append((key, title, machine or (backend.machines[0] if getattr(backend, "machines", None) else ""),
                     fname, prog if fname else [], typed if fname else lines, keys, ours, item.get("note", ""), item.get("done", "")))
    out = ["# Comparison with a reference emulator: %s" % dialect, "",
           "Generated by `python tools/testsuite/suite.py %s --export` from `tests/%s/reference.json`. Our results are "
           "INFERRED. Fill the last column with `same` or with what the reference emulator shows." % (dialect, dialect), "",
           "If a file does not load, type the program lines of its row instead.", "",
           "| Id | What | RAM | File to load | Program in the file | Type after loading | Keys | Our emulator | Reference emulator |",
           "|---|---|---|---|---|---|---|---|---|"]
    for key, title, machine, fname, prog, typed, keys, ours, note, done in rows:
        cell = lambda t: str(t).replace("|", "\\|")
        if len(prog) > 6:
            prog = prog[:2] + ["... (%d lines in all) ..." % len(prog)] + prog[-2:]
        out.append("| %s | %s%s | %s | %s | %s | %s | %s | %s | %s |" % (
            cell(key), cell(title), (" (" + cell(note) + ")") if note else "", machine, ("`%s`" % fname) if fname else "-",
            "<br>".join("`%s`" % cell(x) for x in prog) or "-",
            "<br>".join("`%s`" % cell(x) for x in typed) or "-",
            ("`%s`" % cell(keys.replace("\n", " NEWLINE "))) if keys else "-", cell(ours), cell(done)))
    open(os.path.join(outdir, "CHECKLIST.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out))
    return 0


# ------------------------------------------------------------------ manual backends (no emulator: sheet out, results in)
def manual_items(dialect, backend):
    """-> (items, skipped). Items: the cases of tests/<dialect>/tests.json, then the examples of the data that have a
    machine-readable expected result; a case that lists examples in `covers` replaces them."""
    cases = load_json(os.path.join(ROOT, "tests", dialect, "tests.json"), [])
    covered = {k for c in cases for k in c.get("covers", [])}
    items = []
    for c in cases:
        lines = list(c.get("lines", []))
        if lines and lines[-1].lstrip()[:1].isdigit():
            lines.append("RUN")
        exp = c.get("expected")
        if isinstance(exp, list):
            exp = " | ".join(exp)
        items.append(dict(id=c["id"], title=c.get("title", c["id"]), part="instrument" if c.get("kind") == "instrument" else "cases",
                          topic=c.get("topic", ""), lines=lines, steps=c.get("steps"), keys=c.get("keys"), expected=exp,
                          read=c.get("read") or backend.read_hint(lines), source=c.get("source", ""),
                          needs=c.get("needs") or backend.needs(lines), note=c.get("note", ""), covers=c.get("covers", [])))
    skipped = 0
    for (_, key), ex in load_examples(dialect, backend).items():
        if key in covered:
            continue
        want = parse_expected(ex.get("expected"))
        if want is None:
            skipped += 1
            continue
        shown = want[0] + ([want[1]] if want[1] else [])
        lines = [x for x in ex["code"].split("\n") if x.strip()]
        if lines and lines[-1].lstrip()[:1].isdigit():
            lines.append("RUN")
        src = ("manual" + (" p.%s" % ex["page"] if ex.get("page") else "")) if ex.get("manual") else "example written by Claude (verified 0)"
        items.append(dict(id=key, title=ex["title"], part="examples", topic="", lines=lines, steps=None, keys=None,
                          expected=" | ".join(x if x.strip() else "(empty)" for x in shown), read=backend.read_hint(lines),
                          source=src, needs=backend.needs(lines), note=ex.get("description") or "", covers=[]))
    return items, skipped


PART_TITLES = {"cases": "A. Cases from the open questions of the data",
               "examples": "B. Examples of the data that have an expected result",
               "instrument": "C. Cases that need an instrument besides the keyboard (tape file read on a computer ...)"}


def cmd_sheet(dialect, outdir, only=None):
    backend = load_backend(dialect, runnable=False)
    items, skipped = manual_items(dialect, backend)
    if only:
        keep = {"cases": ("cases", "instrument"), "examples": ("examples",)}[only]
        items = [i for i in items if i["part"] in keep]
    order = {"cases": 0, "examples": 1, "instrument": 2}
    items.sort(key=lambda i: order[i["part"]])          # stable: file order inside each part
    os.makedirs(outdir, exist_ok=True)
    for i in items:
        i["how"] = i["steps"] or backend.steps(i["lines"], i["keys"])
        i["hints"] = ", ".join(backend.keyhints(i["lines"]))
    md = ["# %s: sheet to do by hand" % dialect, "",
          "Generated by `python tools/testsuite/suite.py %s --sheet` from `tests/%s/tests.json` and `data/%s.py`. "
          "%d items. Give the filled `SHEET.csv` (columns Observed, Where, Note) back to the suite: "
          "`--results SHEET.csv`." % (dialect, dialect, backend.data_file, len(items)), ""]
    md += ["## Before you start", ""] + backend.preamble() + [""]
    part, n = None, 0
    for i in items:
        n += 1
        if i["part"] != part:
            part = i["part"]
            md += ["## " + PART_TITLES[part], ""]
        md += ["### %d. `%s` - %s%s" % (n, i["id"], i["title"], ("  [%s]" % i["topic"]) if i["topic"] else ""), ""]
        if i["needs"]:
            md += ["**Needs:** %s" % i["needs"], ""]
        md += ["**Steps**", "", "```"] + i["how"] + ["```", ""]
        if i["hints"]:
            md += ["**Keys:** %s" % i["hints"], ""]
        md += ["**Expected:** %s" % (("`%s`" % i["expected"]) if i["expected"] is not None else "none (an observation: write what you see)"),
               "(source: %s)" % (i["source"] or "-"), ""]
        if i["note"]:
            md += ["**Note:** %s" % i["note"], ""]
        md += ["**How to read:** %s" % i["read"], "",
               "**Observed:** ______________________________________________", "",
               "**Where:** [ ] PokecomGO2   [ ] real machine   [ ] other        **Note:** ________________________", "", "---", ""]
    with open(os.path.join(outdir, "SHEET.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    with open(os.path.join(outdir, "SHEET.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "part", "title", "needs", "steps", "keys", "expected", "how_to_read", "source", "observed", "where", "note"])
        for i in items:
            w.writerow([i["id"], i["part"], i["title"], i["needs"], "\n".join(i["how"]), i["hints"],
                        "" if i["expected"] is None else i["expected"], i["read"], i["source"], "", "", ""])
    print("%s: %d items (%s) -> %s/SHEET.md, SHEET.csv" % (dialect, len(items), ", ".join(
        "%s %d" % (p, sum(1 for i in items if i["part"] == p)) for p in order if any(i["part"] == p for i in items)), outdir))
    if skipped and not only == "cases":
        print("%d examples have no machine-readable expected result and are not in the sheet" % skipped)
    return 0


def norm_reading(text):
    """What was shown, comparable: displays separated by |, empty = '', an error as 'error N', blanks collapsed."""
    t = (text or "").strip()
    out = []
    for p in re.split(r"\s*\|\s*", t):
        p = re.sub(r"\s+", " ", p).strip()
        m = re.fullmatch(r"(?i)(?:error|err\.?)\s*(\d+)\b.*", p)
        if m:
            p = "error " + m.group(1)
        if p.lower() in ("(empty)", "empty", "<empty>"):
            p = ""
        out.append(p)
    return " | ".join(out)


def read_results(path):
    raw = open(path, encoding="utf-8-sig").read()
    if path.lower().endswith(".json"):
        rows = json.loads(raw)
        if isinstance(rows, dict):
            rows = [dict(v, id=k) for k, v in rows.items()]
    else:
        first = raw.splitlines()[0] if raw.strip() else ""
        delim = ";" if first.count(";") > first.count(",") else ","
        rows = list(csv.DictReader(io.StringIO(raw), delimiter=delim))
    return [{(k or "").strip().lower(): (v if v is not None else "") for k, v in r.items()} for r in rows]


def cmd_results(dialect, path, report_path=None):
    backend = load_backend(dialect, runnable=False)
    items, _ = manual_items(dialect, backend)
    byid = {i["id"]: i for i in items}
    lines, rows_by = [], {}
    unknown = []
    for r in read_results(path):
        rid, obs = str(r.get("id", "")).strip(), str(r.get("observed", ""))
        if not rid or not obs.strip():
            continue                                   # an empty row is a case not done
        if rid not in byid:
            unknown.append(rid)
            continue
        origin = backend.origin_of(r.get("where", ""))
        if (rid, origin) in rows_by:
            lines.append("warning: %s [%s] appears twice, the last row counts" % (rid, backend.origins[origin][0]))
        rows_by[(rid, origin)] = (obs, str(r.get("note", "")), bool(str(r.get("where", "")).strip()))
    counts = {o: {"OK": 0, "DIFFERENCE": 0, "OBSERVED": 0} for o in backend.origins}
    outcome = {}
    for i in items:
        for origin in backend.origins:
            row = rows_by.get((i["id"], origin))
            if not row:
                continue
            obs, note, given = row
            if i["expected"] is None:
                res, why = "OBSERVED", " observed %r" % obs
            elif norm_reading(obs) == norm_reading(i["expected"]):
                res, why = "OK", ""
            else:
                res, why = "DIFFERENCE", " observed %r, expected %r" % (obs, i["expected"])
            outcome[(i["id"], origin)] = (res, norm_reading(obs))
            counts[origin][res] += 1
            lines.append("%s %s [%s]%s%s" % (res, i["id"], backend.origins[origin][0], (":" + why) if why else "",
                                              ("  (note: %s)" % note) if note.strip() else ""))
            if origin == "other" and not given:
                lines.append("    warning: no origin given for %s: treated as other (INFERRED)" % i["id"])
    for rid in unknown:
        lines.append("UNKNOWN %s: not in the sheet" % rid)
    done = {rid for rid, _ in rows_by}
    not_run = [i["id"] for i in items if i["id"] not in done]
    if not_run:
        lines.append("NOT RUN (on no origin): %d items: %s" % (len(not_run), " ".join(not_run)))
    both = [i["id"] for i in items if (i["id"], "simulator") in outcome and (i["id"], "real") in outcome
            and outcome[(i["id"], "simulator")][1] != outcome[(i["id"], "real")][1]]
    if both:
        lines.append("")
        lines.append("Simulator and real machine disagree on: " + " ".join(both)
                     + "  (the simulator is no evidence for the dialect)")
    real_ok = [i["id"] for i in items if outcome.get((i["id"], "real"), ("",))[0] == "OK"]
    real_obs = [i["id"] for i in items if outcome.get((i["id"], "real"), ("",))[0] == "OBSERVED"]
    lines.append("")
    lines.append("Evidence: results of the simulator and of 'other' origins stay INFERRED (note: simulator); only a result of "
                 "the real machine can be used by the user to set verified (the suite never writes it).")
    if real_ok:
        lines.append("Real machine, as expected (the user may set verified): " + " ".join(real_ok))
    if real_obs:
        lines.append("Real machine, observations without an expected result (to read and decide): " + " ".join(real_obs))
    for origin, (label, evidence) in backend.origins.items():
        c = counts[origin]
        ran = sum(1 for i in items if (i["id"], origin) in outcome)
        if origin == "other" and not ran:
            continue
        lines.append("SUMMARY %s [%s]: %d items, OK %d, DIFFERENCE %d, OBSERVED %d, NOT RUN %d" % (
            dialect, label, len(items), c["OK"], c["DIFFERENCE"], c["OBSERVED"], len(items) - ran))
    text = "\n".join(lines)
    print(text)
    if report_path:
        open(report_path, "w", encoding="utf-8").write(text + "\n")
    return 1 if any(c["DIFFERENCE"] for c in counts.values()) else 0


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    dialect, mode = argv[1], argv[2]
    rest = argv[3:]
    if mode == "--examples":
        rp = rest[rest.index("--report") + 1] if "--report" in rest else None
        return cmd_examples(dialect, rp)
    if mode == "--tests":
        rp = rest[rest.index("--report") + 1] if "--report" in rest else None
        files = [x for k, x in enumerate(rest) if x != "--report" and (k == 0 or rest[k - 1] != "--report")]
        return cmd_tests(dialect, files[0] if files else None, rp)
    if mode == "--sheet":
        only = rest[rest.index("--only") + 1] if "--only" in rest else None
        pos = [x for k, x in enumerate(rest) if x != "--only" and (k == 0 or rest[k - 1] != "--only")]
        return cmd_sheet(dialect, pos[0] if pos else os.path.join(ROOT, "tests", dialect, "sheet"), only)
    if mode == "--results":
        rp = rest[rest.index("--report") + 1] if "--report" in rest else None
        files = [x for k, x in enumerate(rest) if x != "--report" and (k == 0 or rest[k - 1] != "--report")]
        if not files:
            raise SystemExit("--results needs the file with the observed results (CSV or JSON)")
        return cmd_results(dialect, files[0], rp)
    if mode == "--compare":
        return cmd_paste_compare(dialect, rest)
    if mode == "--export" and getattr(load_backend(dialect, False), "paste", False):
        return cmd_paste_export(dialect, rest)
    if mode == "--export":
        return cmd_export(dialect, rest[0] if rest else os.path.join(ROOT, "tests", dialect, "reference"))
    if mode == "--demo":
        b = load_backend(dialect)
        print(describe(b, run(b, ["PRINT 2+3"])))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
