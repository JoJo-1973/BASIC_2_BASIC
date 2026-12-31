"""Apple I backend of the test suite: the four Apple I BASIC images run in tools/6502/emu6502 (machine tools/6502/apple1.py).

Contract: see tools/testsuite/backends/zx80.py and tests/PROCEDURE.md.

Apple I specifics (all INFERRED until compared with POM1 or a real Apple-1):
- machines: the four versions of the interpreter, "C", "D", "H" (Huston), "N" (Nelson's patch). Each image is built in memory
  from its listing in data/sources/apple1/ (tools/6502/apple1_images.build): nothing is written.
- there is no screen memory: the "screen" is the text sent to the display port since the start of the case, without the
  prompt and echo lines (they start with ">"), the monitor prompt and blank lines (the normalisation of tools/6502/runsuite.py).
  There is no report code: an error is a line of that text ("*** BAD NEXT ERR", "STOPPED AT 40"); split_screen gives "".
- keys: typed lines like the others (INPUT reads the next typed line); every part of `keys` ended by "\\n" is one line.
- status: "CRASH" when the interpreter executes BRK or an illegal opcode (the flag `crash` of the old basic.suite),
  "TIMEOUT" when a line does not get back to the keyboard wait loop ($E003) within max_steps (default 600000 per line).
- examples: data/apple1.py has one EXAMPLES_x per layer (C; D over C; H and N over D). For a version, the examples of an
  entry come from the most specific layer of its stack that has examples for that entry, and an entry removed by a layer
  (REMOVE in ENTRIES_x) loses the examples inherited from below (example_layers below: (examples, entries) per layer).
- POM1: paste = True; paste_cases / paste_batches / paste_compare feed `suite.py apple1 --export` and `--compare` (see below).
- cannot do: cassette interface, the real display timing, the 40-column wrap of the screen.
"""
import copy
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "6502"))
from apple1 import Apple1  # noqa: E402
from emu6502 import IllegalOpcode  # noqa: E402
import apple1_images  # noqa: E402

KEY_WAIT = 0xE003


def normalise(text):
    """Lines of output: no prompt/echo lines (they start with >), no monitor prompt, no blank lines."""
    out = []
    for line in re.split(r"[\r\n]+", text):
        line = line.rstrip()
        if not line or line.startswith(">") or line.startswith("\\") or line == "@":
            continue
        out.append(line)
    return out


class Backend:
    name = "apple1"
    supports_keys = True
    machines = ("C", "D", "H", "N")
    data_file = "apple1"
    _C, _D, _H, _N = ("EXAMPLES_C", "ENTRIES_C"), ("EXAMPLES_D", "ENTRIES_D"), ("EXAMPLES_H", "ENTRIES_H"), ("EXAMPLES_N", "ENTRIES_N")
    example_layers = {"C": [_C], "D": [_C, _D], "H": [_C, _D, _H], "N": [_C, _D, _N]}
    steps_per_line = 600000

    def __init__(self, project_root):
        self.root = project_root
        self._boot = {}

    def _fresh(self, machine):
        machine = machine or self.machines[0]
        if machine not in self.machines:
            raise ValueError("unknown Apple I version %r (known: %s)" % (machine, ", ".join(self.machines)))
        if machine not in self._boot:
            c = Apple1(apple1_images.build(machine), dsp=0xD0F2)
            c.run()
            c.screen()
            self._boot[machine] = c
        return copy.deepcopy(self._boot[machine])

    def run_case(self, lines, keys=None, max_steps=None, machine=None):
        per_line = max_steps or self.steps_per_line
        typed = list(lines) + (keys.split("\n")[:-1] if keys else [])
        c = self._fresh(machine)
        out = ">"                 # the prompt printed at start-up (not in the snapshot's output)
        results = []
        for text in typed:
            c.keys = [ord(ch) for ch in text] + [13]
            start, status = c.steps, "OK"
            try:
                while True:
                    r = c.run(c.steps + per_line)
                    if r != "stop:%04X" % KEY_WAIT:
                        status = "CRASH" if r == "brk" else ("TIMEOUT" if r == "timeout" else r)
                        break
                    if not c.keys:
                        break
                    c.step()
            except IllegalOpcode:
                status = "CRASH"
            out += c.screen()
            results.append(dict(text=text, status=status, screen=normalise(out), steps=c.steps - start,
                                kind="PROGRAM LINE" if text.lstrip()[:1].isdigit() else "COMMAND"))
            if status != "OK":
                break
        return results

    def split_screen(self, result):
        return list(result.get("screen", [])), ""

    # ---- POM1: the cases pasted by hand into the emulator (text, not a file it loads)
    paste = True
    paste_prelude = ("SCR", "CLR")          # BASIC commands: erase the program, clear the variables

    def paste_cases(self, cases, machine):
        """(exported, left_out): the cases of the version with a screen expected and no special status are pasted; a case
        that crashes our emulator (status CRASH) or has no expectation is left out, with the reason; "observe": true pastes it anyway (the result is only an observation)."""
        out, skipped = [], []
        only = os.environ.get("APPLE1_ONLY")       # e.g. "gaps:": export only the cases whose source starts with it
        for c in cases:
            if machine not in (c.get("machines") or [c.get("machine")] or []):
                continue
            if only and not str(c.get("source", "")).startswith(only):
                continue
            if c.get("after"):
                skipped.append((c["id"], "depends on another case"))
            elif c.get("status"):
                skipped.append((c["id"], "status %s on our emulator: not run on POM1" % c["status"]))
            elif "screen" not in c and not c.get("observe"):
                skipped.append((c["id"], "observation, no expected result"))
            else:
                out.append(c)
        return out, skipped

    def paste_batches(self, cases, machine, n=12):
        """[(file name, ids, text)]: n cases per file; a case that changes HIMEM/LOMEM (flag reinit) is alone in its file
        (BASIC must be entered again afterwards). Each case starts with the marker line PRINT "== ID"."""
        def text(cs):
            lines = []
            for c in cs:
                lines += list(self.paste_prelude) + ['PRINT "== %s"' % c["id"]] + c["lines"]
            return "\n".join(lines) + "\n"
        normal = [c for c in cases if not c.get("reinit")]
        files = [("apple1_%s_batch%02d.txt" % (machine, k // n + 1), [c["id"] for c in normal[k:k + n]], text(normal[k:k + n]))
                 for k in range(0, len(normal), n)]
        files += [("apple1_%s_reinit_%s.txt" % (machine, c["id"]), [c["id"]], text([c])) for c in cases if c.get("reinit")]
        return files

    compare_needs_machine = True

    def paste_compare(self, cases, machine, transcripts):
        """{id: (observed lines, expected lines, id)} for the cases found in the transcripts [(file name, text)] copied from
        the POM1 screen; the expected is None for an id that was not exported."""
        want = {c["id"]: c for c in cases}
        found = {}
        for _name, text in transcripts:
            cur = None
            blocks = {}
            for line in re.split(r"[\r\n]+", text):
                m = re.match(r"^\s*== ([A-Za-z0-9]+)\s*$", line)
                if m:
                    cur = m.group(1)
                    blocks[cur] = []
                elif cur is not None:
                    blocks[cur].append(line)
            for tid, lines in blocks.items():
                found[tid] = (normalise("\n".join(lines)), want[tid].get("screen") if tid in want else None, tid)
        return found

    def export_program(self, lines, machine=None):
        """The program as text to paste into POM1 (after entering BASIC with E000R)."""
        return ("\n".join(lines) + "\n").encode("ascii"), ".txt"
