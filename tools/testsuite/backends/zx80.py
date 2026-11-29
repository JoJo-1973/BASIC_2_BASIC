"""ZX80 backend of the test suite: the real ZX80 ROM executed in tools/z80/emu_z80.

Contract every backend must follow (see tests/PROCEDURE.md):
    class Backend:
        name = "zx80"
        supports_keys = False                 # True when run_case() can inject key presses (INPUT, INKEY$ ...)
        machines = ("16K",)                   # machine variants run_case() accepts; the first is the default
        def __init__(self, project_root)      # builds/loads the machine once
        def run_case(self, lines, keys=None, max_steps=3000000, machine=None) -> list of result dicts, one per line
        def split_screen(self, result) -> (screen_lines, report_text)
        def export_program(self, lines, machine=None) -> (bytes, extension)   # optional: a file for a reference emulator
    result dict: text, status ("OK" or a problem text), kind ("PROGRAM LINE"/"COMMAND"), screen (list of lines),
                 steps; the rest is backend specific.

ZX80 specifics (all INFERRED until compared with a reference emulator or the real machine):
- keys: a string; every part ended by "\\n" is one answer to INPUT. When the program stops in the editor waiting for
  input, the answer is inserted at the cursor through EDC-2 (the same entry point used to type program lines), then
  ED-ENTER is run. So the answer is given as characters, not as presses of the key matrix: the K/L/SHIFT mode logic of
  the keyboard routine is not exercised. A numeric answer is tokenized as an expression; a string answer goes between
  the quotes that INPUT puts in the edit line, as character codes. An answer that fails the syntax check gives the
  status "INPUT REJECTED" (on the machine the error marker appears and the ROM waits for a correction).
- machines: "16K" = RAM $4000-$7FFF (RAM-READ at start-up finds the top at $8000); "1K" = 1K of RAM mirrored over
  $4000-$7FFF (partial address decoding, so RAM-READ finds the top at $4400), for the "No room" (4/n) cases.
- screen: when the ROM prints a report (MAIN-5, $04A8) the display file is read when it gets back to MAIN-EXEC, i.e. the
  output and the report line that stay on the screen until a key is pressed. When it jumps to MAIN-EXEC without a report
  (LIST, NEW, a program line, a reset) the screen is read after the automatic listing, when the editor waits at LINE-DONE:
  the result has listing=True, the upper screen holds the listing and the report is empty. The lower screen (edit line)
  is not returned.
- export: export_program() types the program lines, enters SAVE and stops where the SAVE routine starts ($01B6): the
  bytes from $4000 to E_LINE-1 are what the ROM would send to the tape (TEST-END), i.e. a ZX80 ".o" file, loaded at $4000.
  check_export() loads such a file into a fresh machine, goes to MAIN-EXEC and returns the automatic listing.
- cannot do: timing, the TV picture (the display file is read from memory), tape (LOAD/SAVE time out), the key matrix.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "z80"))
import asm_z80  # noqa: E402
import emu_z80  # noqa: E402
import zx80_runner as zr  # noqa: E402
import zx80_tokenize as tk  # noqa: E402

E_LINE = 0x400A
LINE_DONE, MAIN_EXEC, ED_ENTER, X_PTR = zr.LINE_DONE, zr.MAIN_EXEC, zr.ED_ENTER, zr.X_PTR
SAVE_ROUTINE = 0x01B6    # SAVE: from here the routine saves $4000 .. E_LINE-1
MAIN_5 = 0x04A8          # prints the report line, then waits for a key (KEYBOARD) and jumps to MAIN-EXEC


class Z80Mirrored(emu_z80.Z80):
    """Z80 whose RAM is ``ram_size`` bytes mirrored over $4000-$7FFF (the core is not changed: rb/wb/fetch only)."""
    ram_size = 1024

    def _map(self, a):
        a &= 0xFFFF
        if 0x4000 <= a < 0x8000:
            return 0x4000 | (a & (self.ram_size - 1))
        return a

    def rb(self, addr):
        return self.mem[self._map(addr)]

    def wb(self, addr, v):
        a = self._map(addr)
        for lo, hi in self.rom_ranges:
            if lo <= a <= hi:
                return
        self.mem[a] = v & 0xFF

    def fetch(self):
        v = self.mem[self._map(self.pc)]
        self.pc = (self.pc + 1) & 0xFFFF
        return v


class SmallMachine(zr.Machine):
    """zr.Machine booted on a CPU with mirrored RAM."""

    def __init__(self, rom, ram_size):
        self.rom = rom
        cpu = Z80Mirrored(pc=0, rom_ranges=[(0, 0xFFF)], stop_at={MAIN_EXEC})
        cpu.ram_size = ram_size
        cpu.load(0, rom)
        assert cpu.run(2000000) == "stop:%04X" % MAIN_EXEC
        cpu.stop_at = {LINE_DONE}
        assert cpu.run(2000000) == "stop:%04X" % LINE_DONE
        self.idle = cpu


class Backend:
    name = "zx80"
    supports_keys = True
    machines = ("16K", "1K")
    listing = os.path.join("data", "sources", "zx80", "Sinclair-ZX80.asm")

    def __init__(self, project_root):
        self.machine = zr.Machine(os.path.join(project_root, self.listing))
        self._variants = {"16K": self.machine}

    def _get(self, machine):
        machine = machine or "16K"
        if machine not in self._variants:
            if machine != "1K":
                raise ValueError("unknown ZX80 machine %r (known: %s)" % (machine, ", ".join(self.machines)))
            self._variants[machine] = SmallMachine(self.machine.rom, 1024)
        return self._variants[machine]

    @staticmethod
    def _answer_codes(cpu, text):
        if cpu.rb(cpu.rw(E_LINE)) == tk.QUOTE:          # string INPUT: the edit line starts with the opening quote
            return [tk._char(c, "in an INPUT answer") for c in text]
        return list(tk.tokenize("PRINT " + text)[1][1:])  # numeric INPUT: an expression

    @staticmethod
    def _after_enter(cpu, result, max_steps):
        start = cpu.steps

        def done(res):
            result["steps"] = result.get("steps", 0) + cpu.steps - start
            if not res.startswith("stop:"):
                result["status"] = "TIMEOUT" if res == "timeout" else res
                return False
            return True

        res = zr.run_to(cpu, {MAIN_EXEC, LINE_DONE, MAIN_5}, max_steps)
        if not done(res):
            return result
        if res == "stop:%04X" % LINE_DONE:            # the editor waits without going through MAIN-EXEC: INPUT
            result["status"] = "WAITING FOR A KEY"
            return result
        listing = res == "stop:%04X" % MAIN_EXEC
        # MAIN-5: the report is printed, then KEYBOARD, then MAIN-EXEC; no report: read the automatic listing
        res = zr.run_to(cpu, {LINE_DONE} if listing else {MAIN_EXEC, LINE_DONE}, max_steps)
        if not done(res):
            return result
        line_no = cpu.rw(zr.PPC)
        result.update(status="OK", screen=zr.screen_text(cpu), listing=listing,
                      error=(cpu.rb(zr.ERR_NR) + 1) & 0xFF,
                      line=(line_no if line_no < 0x4000 else line_no - 0x10000))
        return result

    def _enter(self, cpu, text, max_steps):
        num, body = tk.tokenize(text)
        codes = ([28 + int(d) for d in str(num)] if num is not None else []) + list(body)
        err = zr.type_line(cpu, codes)
        if err:
            return dict(status="TYPING: " + err)
        if cpu.rw(X_PTR):
            return dict(status="SYNTAX", syntax_error_at=cpu.rw(X_PTR))
        cpu.pc = ED_ENTER
        return self._after_enter(cpu, {}, max_steps)

    def run_case(self, lines, keys=None, max_steps=3000000, machine=None):
        cpu = self._get(machine).fresh()
        answers = (keys or "").split("\n")       # the last part has no NEWLINE: typed but not entered
        results = []
        for n, text in enumerate(lines):
            try:
                r = self._enter(cpu, text, max_steps)
                kind = "PROGRAM LINE" if tk.tokenize(text)[0] is not None else "COMMAND"
            except tk.TokenizeError as e:
                r, kind = dict(status="TOKENIZE: %s" % e), None
            r["text"] = text
            if n == len(lines) - 1:
                while r["status"] == "WAITING FOR A KEY" and answers and (len(answers) > 1 or answers[0]):
                    ans = answers.pop(0)
                    try:
                        err = zr.type_line(cpu, self._answer_codes(cpu, ans))
                    except tk.TokenizeError as e:
                        err = "TOKENIZE: %s" % e
                    r.setdefault("answers", []).append(ans)
                    if err:
                        r["status"] = "INPUT: " + err
                        break
                    if not answers:                  # last part without NEWLINE: left in the edit line
                        break
                    if cpu.rw(X_PTR):
                        r["status"] = "INPUT REJECTED"
                        break
                    cpu.pc = ED_ENTER
                    r = self._after_enter(cpu, r, max_steps)
                    r["kind"] = kind
            results.append(r)
            if r["status"] != "OK":
                break
            r["kind"] = kind
            zr.run_to(cpu, {LINE_DONE}, 2000000)
        return results

    def export_program(self, lines, machine=None):
        cpu = self._get(machine).fresh()
        for text in lines:
            if tk.tokenize(text)[0] is None:
                raise ValueError("only program lines can be exported: %r" % text)
            r = self._enter(cpu, text, 3000000)
            if r["status"] != "OK":
                raise ValueError("line %r: %s" % (text, r["status"]))
            zr.run_to(cpu, {LINE_DONE}, 2000000)
        zr.type_line(cpu, tk.tokenize("SAVE")[1])
        cpu.pc = ED_ENTER
        if zr.run_to(cpu, {SAVE_ROUTINE}, 3000000) != "stop:%04X" % SAVE_ROUTINE:
            raise ValueError("SAVE not reached")
        return bytes(cpu.rb(a) for a in range(0x4000, cpu.rw(E_LINE))), ".o"

    def check_export(self, data, machine=None):
        cpu = self._get(machine).fresh()
        cpu.load(0x4000, data)
        cpu.pc = MAIN_EXEC
        if zr.run_to(cpu, {LINE_DONE}, 3000000) != "stop:%04X" % LINE_DONE:
            return None
        lines = zr.screen_text(cpu)
        while lines and lines[-1] == "":
            lines.pop()
        return lines

    def split_screen(self, result):
        if result.get("listing"):
            lines = list(result.get("screen", []))
            while lines and lines[-1] == "":
                lines.pop()
            return lines, ""
        return zr.upper_screen(result)
