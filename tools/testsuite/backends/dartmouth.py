"""Dartmouth BASIC backend of the test suite: no emulator here, the examples are run by hand on DTSS-Win (Kurtz's simulator of
the GE-235 / Dartmouth Time-Sharing System, compiler of February 1965) and the transcripts are compared by the suite.

Contract: see tools/testsuite/backends/zx80.py and tests/PROCEDURE.md ("Paste export"). Replaces tools/dartmouth/make_tests.py.

- machines: the editions "1", "2", "3" of the language (the compiler of Feb 1965 cannot run the 4th edition or Card BASIC).
  The examples of an edition are those of EXAMPLES_n of data/dartmouth.py (layers are independent, no inheritance).
- paste_only: nothing runs here (`--examples`, `--tests` refuse). DTSS-Win takes no paste: a program is typed or loaded with OLD.
  `--export` writes one file per example (T001, T002 ...: UPPER CASE, 6 characters at most, no extension, CR LF line ends)
  and INDEX.md with the three lines to type for each: `old`, the name of the file (answer to OLD PROGRAM NAME--), `run`
  (the commands are accepted in lower case; the program lines and the names of the files must be UPPER CASE: a lower case
  program line gives ILLEGAL INSTRUCTION / ILLEGAL NUMBER). The whole session is saved with the Print of DTSS-Win in one log and
  `--compare` reads that log. There is no RUN.TXT.
- left out: examples already `verified` (they were run on DTSS-Win: that is what verified means); the same program in several
  editions is exported once (the first edition that has it). The number Tnnn is stable: a program keeps its name (tests/dartmouth/names.json, written by --export),
  a new program takes the next number, a name is never reused (adding, removing or verifying examples does not shift the names)
  (INDEX.md records the key of every Tnnn).
- expectations: the `expected` text of the example (INFERRED: written from the manuals, not from DTSS-Win); an example with
  no `expected`, or that needs INPUT, is an observation. A line `...` in the expected text stands for any number of lines.
- reading the log (format of tests/dartmouth/logs/exploration/DTSS-Win_LOG_sample.txt, md5 46d55860): a block starts at the line
  `OLD PROGRAM NAME--Tnnn` (the name typed at the question) or `OLD Tnnn` (the name typed with the command; OLD prints no READY.); in it, the output of the run is what follows the heading of the line after
  `run` (`Tnnn  hh:mm   MON dd, yyyy`) up to the line `TIME n SECS.`. The echo of the commands (`old`, `list`, `run`, in lower
  case too), the listing, the heading, blank lines and the lines `READY` are dropped; blanks are compared collapsed (the
  lines of the log have trailing blanks and the messages double spaces). Errors are lines of the output ("TOO  MANY  LOOPS     IN 140"): they are
  compared as they are, the format of the line numbers in them is not interpreted. A transcript file named Tnnn.txt with no
  block is taken whole as the output of Tnnn.
- END: every program must have one (the simulator sends no end-of-message code: without END the compiler reads past the last
  line and prints ten ILLEGAL NUMBER, the number of the line cut by a line feed: "IN " / "01", instead of NO END INSTRUCTION);
  `--export` refuses a program without END (unless the case says "no_end": true: a case that tests exactly that). Those garbled messages are dropped when the log is read and replaced by one line `[END MISSING: ILLEGAL NUMBER repeated]`
  (the expected `screen` of a case that tests the missing END). A case of
  tests/dartmouth/tests.json with "errors": true is compared on its first message(s) only (at most 10 messages per
  compilation, the later ones repeat; the line numbers of repeated messages are not read).
- cannot do: anything beyond the text of the terminal (timing, the typewriter glyphs).
"""
import json
import os
import re

NAME_RE = re.compile(r"^\s*OLD(?:\s+PROGRAM\s+NAME--\s*|\s+)(T\d{3,4}|B\d{2})\s*$", re.I)    # "OLD PROGRAM NAME--T001" or "OLD T001"; B01-B14 = numeric battery
HEAD_RE = re.compile(r"^\s*(T\d{3,4}|B\d{2})\s+\d{1,2}:\d\d\s+[A-Z]{3}\s+\d{1,2},\s*\d{4}\s*$", re.I)
NO_END_SEEN = "[END MISSING: ILLEGAL NUMBER repeated]"
END_RE = re.compile(r"^\s*TIME\s+\d+\s+SECS\.?\s*$", re.I)


class Backend:
    name = "dartmouth"
    supports_keys = False
    machines = ("1", "2", "3")
    data_file = "dartmouth"
    example_layers = {"1": [("EXAMPLES_1", "ENTRIES_1")], "2": [("EXAMPLES_2", "ENTRIES_2")], "3": [("EXAMPLES_3", "ENTRIES_3")]}
    paste = True
    paste_only = True
    paste_from_examples = True
    compare_needs_machine = False

    def __init__(self, project_root):
        self.root = project_root

    def run_case(self, lines, keys=None, max_steps=None, machine=None):
        raise SystemExit("dartmouth has no emulator here: --export writes the files for DTSS-Win, --compare reads its transcripts")

    def split_screen(self, result):
        return [], ""

    # ---- names and selection
    NAMES_FILE = ("tests", "dartmouth", "names.json")

    @staticmethod
    def _key(c):
        """The program as it is pasted (the up arrow is written ^): the key of its name."""
        return "\n".join(x.replace("\u2191", "^") for x in c["lines"])

    def _load_names(self):
        """{program text: Tnnn}, kept in tests/dartmouth/names.json: a program keeps its name when examples are added, removed or
        verified, and a name is never reused; a new program takes the number after the highest one (`--export` saves it)."""
        if getattr(self, "_names", None) is None:
            path = os.path.join(self.root, *self.NAMES_FILE)
            data = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {"programs": {}}
            self._names = {text: name for name, text in data["programs"].items()}
            self._next = max([int(n[1:]) for n in data["programs"]] + [0]) + 1
            self._added = False
        return self._names

    def _owners(self, cases):
        """({id: name}, [case that owns each name]): verified examples left out, identical programs once, names stable."""
        known = self._load_names()
        names, owners, seen = {}, [], set()
        for c in cases:
            if c.get("verified"):
                continue
            if c.get("file"):                      # a program with a fixed file name (the numeric battery B01-B14): no Tnnn is given
                names[c["id"]] = c["file"]
                owners.append(c)
                continue
            key = self._key(c)
            if key not in known:
                known[key] = "T%03d" % self._next
                self._next += 1
                self._added = True
            if key not in seen:
                seen.add(key)
                owners.append(c)
            names[c["id"]] = known[key]
        return names, owners

    def paste_names_save(self):
        """Called by --export: writes the names of the new programs to tests/dartmouth/names.json."""
        known = self._load_names()
        if not self._added:
            return
        path = os.path.join(self.root, *self.NAMES_FILE)
        data = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {"note": "", "programs": {}}
        data["programs"] = {name: text for text, name in sorted(known.items(), key=lambda kv: kv[1])}
        open(path + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(data, indent=1, ensure_ascii=False))
        os.replace(path + ".new", path)
        self._added = False

    def paste_cases(self, cases, machine=None):
        names, owners = self._owners(cases)
        out, skipped = [], []
        for c in cases:
            if machine and machine not in c["machines"]:
                continue
            if c.get("verified"):
                skipped.append((c["id"], "already verified"))
            elif c not in owners:
                skipped.append((c["id"], "same program as %s" % names[c["id"]]))
            else:
                c = dict(c, file=names[c["id"]])
                if re.search(r"\bINPUT\b", "\n".join(c["lines"])) and not c.get("errors"):
                    c["hand"] = True
                    c.pop("screen", None)
                out.append(c)
        return out, skipped

    def paste_batches(self, cases, machine=None, n=12):
        """One file per example, to load with OLD (CR LF, upper case)."""
        files = []
        for c in cases:
            lines = [x.replace("\u2191", "^") for x in c["lines"]]
            assert all(x == x.upper() for x in lines), "%s: a program line is not in upper case" % c["id"]
            assert c.get("no_end") or any(re.match(r"^\s*(\d+\s*)?END\b", x) for x in lines), \
                "%s: the program has no END (the simulator sends no end-of-message code: ten ILLEGAL NUMBER)" % c["id"]
            files.append((c["file"], [c["id"]], ("\r\n".join(lines) + "\r\n").encode("ascii")))
        return files

    def paste_index(self, cases, machine=None):
        out = ["", "| Name | Example | What | Expected (INFERRED) | Note |", "|---|---|---|---|---|"]
        cell = lambda t: str(t or "").replace("|", "\\|").replace("\n", "<br>")
        for c in cases:
            note = ("answers to type after `run`: " if c.get("hand") else "") + cell(c.get("description"))
            out.append("| %s | %s | %s | %s | %s |" % (c["file"], cell(c["id"]), cell(c.get("title")),
                                                       cell("\n".join(c["screen"])) if "screen" in c else "(observation)", note))
        out += ["", "Lines to type in DTSS-Win, in this order (lower case is accepted for the commands; the name is the file name):", "", "```"]
        for c in cases:
            out += ["old", c["file"], "run"]
        out += ["```", "", "Then Print the whole session to one log and give it to `suite.py dartmouth --compare LOG`."]
        return out

    # ---- transcripts
    @staticmethod
    def _drop_garbled(out):
        """DTSS-Win repeats ILLEGAL NUMBER up to ten messages when the program has no END, with the line number cut by a
        line feed ("IN " / "01"): those messages (and the stray digits after them) are not part of the output."""
        res, k, seen = [], 0, False
        while k < len(out):
            if re.match(r"^\s*ILLEGAL\s+NUMBER\s+IN\s*$", out[k]):
                seen = True
                k += 2 if k + 1 < len(out) and re.match(r"^\s*\d+\s*$", out[k + 1]) else 1
                continue
            res.append(out[k])
            k += 1
        return res + ([NO_END_SEEN] if seen else [])

    @staticmethod
    def _output(block):
        """The output of the run in the lines of one block (see the docstring)."""
        start = 0
        for k, l in enumerate(block):
            if re.match(r"^\s*run\s*$", l, re.I):
                start = k + 1
        out, seen_head = [], False
        for l in block[start:]:
            if HEAD_RE.match(l):
                seen_head = True
                continue
            if END_RE.match(l):
                break
            s = l.rstrip()
            if not seen_head or not s.strip() or re.match(r"^\s*READY\.?\s*$", s):
                continue
            out.append(s)
        return Backend._drop_garbled(out)

    def paste_compare(self, cases, machine, transcripts):
        """{id: (observed lines, expected lines or None, label)}. transcripts: [(file name, text)]."""
        by_file = {c["file"]: c for c in cases}
        found = {}
        for fname, text in transcripts:
            lines = re.split(r"[\r\n]+", text)
            blocks, cur = {}, None
            for l in lines:
                m = NAME_RE.match(l)
                if m:
                    cur = m.group(1).upper()
                    blocks[cur] = []
                elif re.match(r"^\s*OLD\b", l, re.I):
                    cur = None                      # a mistyped OLD (`OLD T 257`) ends the block: its later RUN is not the run of the program before
                elif cur is not None:
                    blocks[cur].append(l)
            got = {name: self._output(b) for name, b in blocks.items()}
            if not blocks:
                stem = re.match(r"^(T\d{3,4}|B\d{2})\b", fname.rsplit("/", 1)[-1].rsplit("\\", 1)[-1], re.I)
                if stem:
                    got[stem.group(1).upper()] = [x.rstrip() for x in lines if x.strip() and not re.match(r"^\s*READY", x)]
            for name, out in got.items():
                c = by_file.get(name)
                exp = self._expected(c) if c else None
                if c is not None and c.get("errors") and exp:
                    out = out[:len(exp)]           # an error case: only the first message(s), the rest is repetition (max 10)
                found[c["id"] if c else name] = (out, exp, c["id"] if c else name)
        return found

    @staticmethod
    def not_testable(c):
        """Reason, or None. The examples of edition 3 (ids `3: ...`) use features that the compiler of February 1965 that
        DTSS-Win runs does not have (RESTORE, MAT, SGN, INT as floor, minus after a power): when their result differs from the
        expected one it is NOT TESTABLE here, not a FAIL (a result that matches is still a PASS)."""
        if str(c["id"]).startswith("3: "):
            return "edition 3 feature, not run by the February 1965 compiler of DTSS-Win"
        return None

    @staticmethod
    def _expected(c):
        return [x.rstrip() for x in c["screen"] if x.strip()] if "screen" in c else None

    def paste_match(self, got, exp):
        """Lines compared with every run of blanks collapsed and the ends stripped (DTSS-Win pads its lines and doubles the
        spaces of its messages); a line `...` in exp stands for any number of lines."""
        norm = lambda l: " ".join(l.split())
        got = [norm(x) for x in got]
        exp = [norm(x) for x in exp]

        def m(i, j):
            if j == len(exp):
                return i == len(got)
            if exp[j].strip() == "...":
                return any(m(k, j + 1) for k in range(i, len(got) + 1))
            return i < len(got) and got[i] == exp[j] and m(i + 1, j + 1)
        return m(0, 0)
