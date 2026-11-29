"""zx80_runner.py - runs BASIC programs and direct commands on the real ZX80 ROM, inside emu_z80, and reads the result.

Usage:
    python zx80_runner.py <Sinclair-ZX80.asm> --demo
This is the ZX80 machine layer only. Examples and test files are run by the common driver tools/testsuite/suite.py
(backend tools/testsuite/backends/zx80.py): python tools/testsuite/suite.py zx80 --examples | --tests

How it works (the ROM is executed, nothing of BASIC is rewritten):
1. assemble the ROM listing, boot to MAIN-EXEC ($0283) and on to the point where the editor waits for a key
   (LINE-DONE, $031D); that state is the start of every case;
2. a line is "typed" by jumping to the point where the editor inserts a key (EDC-2, $034D) with the code in A: the ROM
   itself makes room, inserts the code, redraws the edit line and runs the syntax check (X_PTR != 0 = syntax error);
3. ENTER is a jump to ED-ENTER ($0408): the ROM adds the line to the program, or runs it as a direct command, and
   comes back to MAIN-EXEC;
4. at that moment the screen has not yet been cleared: the display file (D_FILE..DF_END) holds what the program
   printed and the report line, and ERR_NR ($4000) holds the error code (report = ERR_NR + 1, $FF = report 0).

What it cannot do: INPUT and keyboard reads (no keys are pressed), timing, the real screen (the display file is read
from memory), a 1K RAM (the model has 32K: "No room" cases need a small RAM, see ram_top).
All results are INFERRED until a sample is compared with a reference emulator (EightyOne) or the real machine.

"""
import copy
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import asm_z80
import emu_z80
import zx80_tokenize as tk

MAIN_EXEC, LINE_DONE, EDC_2, ED_ENTER = 0x0283, 0x031D, 0x034D, 0x0408
ERR_NR, PPC, D_FILE, DF_END, X_PTR = 0x4000, 0x4002, 0x400C, 0x4010, 0x4015


class Machine:
    def __init__(self, listing):
        mem, sym = asm_z80.assemble(listing)
        self.rom = asm_z80.to_bytes(mem, 0, 0xFFF)
        assert len(self.rom) == 4096
        cpu = emu_z80.Z80(pc=0, rom_ranges=[(0, 0xFFF)], stop_at={MAIN_EXEC})
        cpu.load(0, self.rom)
        assert cpu.run(2000000) == "stop:%04X" % MAIN_EXEC
        cpu.stop_at = {LINE_DONE}
        assert cpu.run(2000000) == "stop:%04X" % LINE_DONE
        self.idle = cpu

    def fresh(self):
        return copy.deepcopy(self.idle)


KEYBOARD = 0x013F


def run_to(cpu, stop, max_steps):
    """Run until the pc is in ``stop``. The ROM routine KEYBOARD ($013F) also draws the TV picture by executing the display
    file with interrupts (R register, video hardware): it is not emulated, so a call to it is answered as 'frame done, no key
    pressed' (return at once; FRAMES is incremented, as the routine does)."""
    cpu.stop_at = set(stop) | {KEYBOARD}
    left = max_steps
    while True:
        before = cpu.steps
        res = cpu.run(left)
        left -= cpu.steps - before
        if res == "stop:%04X" % KEYBOARD and KEYBOARD not in stop:
            cpu.ww(0x401E, (cpu.rw(0x401E) + 1) & 0xFFFF)
            cpu.pc = cpu.pop()
            if left <= 0:
                return "timeout"
            continue
        return res


def type_line(cpu, codes, max_steps=200000):
    """Insert the codes at the cursor, as the editor does for a key. Returns None or an error text."""
    for c in codes:
        cpu.a, cpu.d, cpu.e = c, 0, c
        cpu.pc = EDC_2
        if run_to(cpu, {LINE_DONE}, max_steps) != "stop:%04X" % LINE_DONE:
            return "the editor did not come back after code %02X" % c
    return None


def screen_text(cpu):
    """The display file as a list of lines of text (the first NEWLINE of the file is not a line)."""
    start, end = cpu.rw(D_FILE), cpu.rw(DF_END)
    lines, cur = [], []
    for addr in range(start + 1, end):
        b = cpu.rb(addr)
        if b == 0x76:
            lines.append("".join(cur).rstrip())
            cur = []
        else:
            inverse = b >= 128 and b < 192
            ch = tk.SCREEN.get(b & 0x3F if inverse else b, "?" if b < 64 else "[%02X]" % b)
            cur.append(ch)
    return lines


def enter_line(cpu, text, max_steps=3000000):
    """Type and enter one line. Returns a dict: kind, screen, report, error, line, status, steps."""
    num, body = tk.tokenize(text)
    codes = (list(str(num).encode()) if False else [28 + int(d) for d in str(num)] if num is not None else []) + list(body)
    err = type_line(cpu, codes)
    if err:
        return dict(status="TYPING: " + err)
    if cpu.rw(X_PTR):
        return dict(status="SYNTAX", syntax_error_at=cpu.rw(X_PTR))
    cpu.pc = ED_ENTER
    start = cpu.steps
    res = run_to(cpu, {MAIN_EXEC, LINE_DONE}, max_steps)
    out = dict(steps=cpu.steps - start)
    if res == "stop:%04X" % LINE_DONE:
        out["status"] = "WAITING FOR A KEY"
        return out
    if res != "stop:%04X" % MAIN_EXEC:
        out["status"] = "TIMEOUT" if res == "timeout" else res
        return out
    lines = screen_text(cpu)
    err_nr = cpu.rb(ERR_NR)
    report_no = (err_nr + 1) & 0xFF
    line_no = cpu.rw(PPC)
    out.update(status="OK", screen=lines, error=report_no,
               line=(line_no if line_no < 0x4000 else line_no - 0x10000),
               kind="PROGRAM LINE" if num is not None else "COMMAND")
    return out


def run_case(machine, lines, max_steps=3000000):
    cpu = machine.fresh()
    results = []
    for text in lines:
        try:
            r = enter_line(cpu, text, max_steps)
        except tk.TokenizeError as e:
            r = dict(status="TOKENIZE: %s" % e)
        r["text"] = text
        results.append(r)
        if r["status"] != "OK":
            break
        if r["kind"] == "COMMAND" or True:
            # back to the waiting state for the next line (MAIN-EXEC redraws the screen)
            run_to(cpu, {LINE_DONE}, 2000000)
    return results


def upper_screen(r):
    """The lines of the upper screen: the display file without the report line (the last non-empty line)."""
    lines = list(r.get("screen", []))
    while lines and lines[-1] == "":
        lines.pop()
    report = lines.pop() if lines else ""
    while lines and lines[-1] == "":
        lines.pop()
    return lines, report


def main(argv):
    if len(argv) < 3 or argv[2] != "--demo":
        print(__doc__)
        return 2
    machine = Machine(argv[1])
    for lines in (["10 PRINT 85 OR 170", "RUN"], ["PRINT 1/0"], ["10 FOR I=1 TO 3", "20 PRINT I", "30 NEXT I", "RUN"],
                  ["PRINT 2**3+1"]):
        for r in run_case(machine, lines):
            if r["status"] != "OK":
                print("  %-30s -> %s" % (r["text"], r["status"]))
            elif r["kind"] != "PROGRAM LINE":
                shown, report = upper_screen(r)
                print("  %-30s -> %s  [report %s]" % (r["text"], " | ".join(x for x in shown if x) or "(empty)", report.strip()))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
