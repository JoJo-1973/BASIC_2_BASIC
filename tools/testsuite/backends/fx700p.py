"""FX-700P backend of the test suite: a MANUAL backend (no emulator with the ROM exists).

The cases are in the usual format (tests/fx700p/tests.json, the examples of data/fx700p.py) but nothing runs here: the suite
exports them as a sheet to be done by hand and reads back what was observed.

    python tools/testsuite/suite.py fx700p --sheet [DIR] [--only cases|examples]   Markdown (printable) + CSV
    python tools/testsuite/suite.py fx700p --results FILE [--report F]            FILE = CSV or JSON: id, observed, where, note

Contract of a manual backend (see tests/PROCEDURE.md): manual = True; no run_case(); the methods below.
    origin_of(text) -> "simulator" | "real" | "other"     what the user wrote in the column "where"
    origins         -> {key: (label, evidence)}           label for the reports, evidence for the results of that origin
    preamble()      -> list of lines for the top of the sheet
    steps(lines, keys) -> list of lines: what to type
    keyhints(lines) -> the one-key abbreviations of the keywords that appear (from ABBREVIATIONS of data/fx700p.py)
    needs(lines)    -> what the case needs besides the keyboard (tape recorder, a key press ...)
    read_hint(lines)-> how to read the result on the one-line display
    extra_examples(g) -> examples that EXAMPLES does not hold

Everything that comes out is INFERRED, apart from what the user observes on the real machine: the user (and only the user)
sets `verified`, and only from a result obtained on the real machine. Results of the PokecomGO2 simulator stay INFERRED
(note "simulator"): the data of the dialect says it skips the commands in a program, treats CLEAR like VAC, and so on.
"""
import os
import re

TAPE = ("SAVE", "LOAD", "VER", "PUT", "GET")


class Backend:
    name = "fx700p"
    manual = True
    supports_keys = False
    machines = ()
    data_file = "fx700p"
    example_layers = None
    origins = {
        "simulator": ("PokecomGO2 (simulator)", "INFERRED, note: simulator"),
        "real": ("real machine", "real machine: the user may set verified"),
        "other": ("other", "INFERRED, note: origin not given or not recognised"),
    }

    def __init__(self, project_root):
        path = os.path.join(project_root, "data", self.data_file + ".py")
        src = open(path, encoding="utf-8").read().split("if __name__")[0]
        g = {"__file__": path}   # data/fx700p.py reads __file__ before the main guard
        exec(compile(src, path, "exec"), g)
        # data/fx700p.py keeps the one-key combinations in KEYSETS (machine id 2 = FX-700P); older versions had ABBREVIATIONS
        self.abbreviations = g["ABBREVIATIONS"] if "ABBREVIATIONS" in g else g["KEYSETS"][2]

    # ---- origin of a result
    @staticmethod
    def origin_of(text):
        t = (text or "").lower()
        if "pokecom" in t or "simul" in t or t.strip() in ("sim", "pcgo2"):
            return "simulator"
        if "real" in t or "reale" in t or "hardware" in t or "fx-700p" in t:
            return "real"
        return "other"

    # ---- the sheet
    def preamble(self):
        return [
            "Start state, once before the first case and again whenever a case has left the machine changed:",
            "- All programs erased (CLEAR A), variables cleared (VAC), display format normal (SET N), printer off (MODE 8).",
            "- Memories as at power-on: DEFM shows ***VAR:26. If it shows more, switch the machine off and on "
            "(this erases the memories too).",
            "- Angle unit: the cases that depend on it set it themselves (MODE 4 = degrees).",
            "- A command refused in one mode (RUN / WRT) may be accepted in the other: write which one worked in the note.",
            "- The memory is small: do not leave programs of earlier cases around. A program case starts with CLEAR and VAC (it is a step).",
            "",
            "How to write what you see (column Observed):",
            "- Write successive displays in order, separated by ` | `. Press EXE when the program stops waiting for it.",
            "- An empty display is written `(empty)`. A number is written as shown (keep the sign position: `N= 15`).",
            "- An error is written `error N`, N being the number shown after ERR; area and line, if shown, go in the note.",
            "- If something else happens (the machine hangs, the program is erased, a key does nothing) describe it in the "
            "note and write what the display shows in Observed.",
            "- Where: PokecomGO2, real machine, or other. Results of the simulator are not evidence for the dialect.",
        ]

    def keyhints(self, lines):
        text = re.sub(r'"[^"]*"', '""', "\n".join(lines))
        out = []
        for kw, how in self.abbreviations.items():
            if kw in ("+", "-", "*", "/", "="):
                continue
            hit = (re.search(r"(?<![A-Z$])%s(?![A-Z$])" % re.escape(kw), text) if kw[0].isalpha() else kw in text)
            if hit:
                out.append("%s = %s" % (kw, how.replace(" + ", "+")))
        return out

    def needs(self, lines):
        words = set(re.findall(r"[A-Z]+", re.sub(r'"[^"]*"', "", "\n".join(lines))))
        out = []
        if words & set(TAPE):
            out.append("tape recorder (connected)")
        if "KEY" in words:
            out.append("a key pressed while the program runs")
        if "INPUT" in words:
            out.append("an answer typed at the ? prompt")
        if re.search(r"MODE\s*7", "\n".join(lines)):
            out.append("printer")
        return ", ".join(out)

    def read_hint(self, lines):
        has_prog = any(l.lstrip()[:1].isdigit() for l in lines)
        if has_prog:
            return "Each value or text the program shows, in order (EXE for the next)."
        return "The result shown after EXE."

    def steps(self, lines, keys=None):
        program = [l for l in lines if l.lstrip()[:1].isdigit()]
        direct = [l for l in lines if not l.lstrip()[:1].isdigit()]
        out = []
        if program:
            out.append("Reset: CLEAR EXE, then VAC EXE.")
            out.append("WRT mode (MODE 1): type each line, then EXE:")
            out += ["    " + l for l in program]
        if direct:
            out.append("RUN mode (MODE 0): type each line, then EXE:")
            out += ["    " + l for l in direct]
        if keys:
            answers = [a for a in keys.split("\n") if a != ""]
            out.append("When the program asks (?), type: " + ", ".join("%s EXE" % a for a in answers) + ".")
        return out

    @staticmethod
    def extra_examples(g):
        return {"%s (%s)" % (name, cat.lower()): items for (name, cat), items in g.get("EXAMPLES_BY_CATEGORY", {}).items()}
