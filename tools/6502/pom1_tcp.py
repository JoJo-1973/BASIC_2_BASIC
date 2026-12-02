#!/usr/bin/env python3
"""Run the paste files of `suite.py apple1 --export` on POM1 (>= 1.9.8) through its Terminal Card and write the transcripts.

POM1 -> the P-LAB Terminal Card panel shows "Listening on port 6502" (default). This script connects to it as a raw TCP client
(no telnet needed), and for every batch file of the export:
  1. sends Ctrl-R (reset the Apple 1) and then `E000R` + CR: BASIC is entered again (the BASIC image must already be loaded in
     POM1: load it once by hand, File > Load Memory; the reset keeps the memory);
  2. types the lines of the file, one at a time, waiting for the output to go quiet after each (longer after RUN);
  3. writes everything that the Apple 1 printed (echo, program output, prompts) to OUT/<file name>.transcript.
Then:  python tools/testsuite/suite.py apple1 --compare OUT/*.transcript --machine V

    python pom1_tcp.py EXPORT_DIR/D --out pom1_D [--host 127.0.0.1] [--port 6502] [--only batch01 ...]
    python pom1_tcp.py --selftest            # checks the mechanics against a fake server, no POM1 needed

Only the Python 3 standard library. NOT yet tried on a real POM1 (written 1/12/2026 from the panel of the Terminal Card): if the
transcripts come out empty or garbled, try --eol lf, --char-delay 0.05, --idle 1 and look at the .raw file written beside them.
"""
import argparse, glob, os, socket, sys, threading, time

CTRL_R = b"\x12"        # reset Apple 1 (Terminal Card, "Ctrl-R / ESC R")
CTRL_L = b"\x0c"        # clear screen


class Telnet:
    """Strips telnet IAC sequences (a raw TCP server sends none, `telnet` clients may) and keeps the 7-bit text."""
    def __init__(self):
        self.state = 0
        self.cmd = 0

    def feed(self, data):
        out = bytearray()
        for b in data:
            if self.state == 0:
                if b == 255:
                    self.state = 1
                else:
                    out.append(b)
            elif self.state == 1:                       # after IAC
                if b == 255:
                    out.append(255)
                    self.state = 0
                elif b in (251, 252, 253, 254):         # WILL WONT DO DONT + option
                    self.state = 2
                elif b == 250:                          # SB ... IAC SE
                    self.state = 3
                else:
                    self.state = 0
            elif self.state == 2:
                self.state = 0
            elif self.state == 3:
                if b == 255:
                    self.state = 4
            elif self.state == 4:
                self.state = 3 if b != 240 else 0
        return bytes(out)


def text_of(raw):
    """Apple 1 output -> text lines: bit 7 dropped, CR -> newline, no NUL."""
    s = bytes(b & 0x7F for b in raw if b not in (0,)).decode("ascii", "replace")
    return s.replace("\r\n", "\n").replace("\r", "\n")


class Session:
    def __init__(self, host, port, eol, char_delay):
        self.sock = socket.create_connection((host, port), timeout=10)
        self.sock.settimeout(0.05)
        self.eol = b"\r" if eol == "cr" else b"\n" if eol == "lf" else b"\r\n"
        self.char_delay = char_delay
        self.tel = Telnet()
        self.raw = bytearray()

    def pump(self, seconds):
        """Read for `seconds`; returns True if something arrived."""
        end, got = time.time() + seconds, False
        while time.time() < end:
            try:
                d = self.sock.recv(4096)
            except socket.timeout:
                continue
            except OSError:
                break
            if not d:
                break
            self.raw += self.tel.feed(d)
            got = True
        return got

    def wait_quiet(self, idle, maxwait):
        """Return when nothing arrives for `idle` seconds (at most `maxwait` in all)."""
        end = time.time() + maxwait
        while time.time() < end:
            if not self.pump(idle):
                return True
        return False                                    # still printing: the case is long (or loops)

    def send(self, data):
        for b in data:
            self.sock.sendall(bytes([b]))
            if self.char_delay:
                self.pump(self.char_delay)

    def line(self, text, idle, maxwait):
        self.send(text.encode("ascii", "replace") + self.eol)
        return self.wait_quiet(idle, maxwait)


def run_file(path, out_dir, a):
    s = Session(a.host, a.port, a.eol, a.char_delay)
    try:
        s.pump(0.3)
        s.send(CTRL_R)
        s.wait_quiet(a.idle, 5)
        s.line(a.enter, a.idle_run, 10)                 # E000R: BASIC cold start
        mark = len(s.raw)                               # the transcript starts at the prompt of BASIC
        done = True
        for line in open(path, encoding="ascii", errors="replace").read().splitlines():
            if not line.strip():
                continue
            quiet = s.line(line, a.idle_run if line.strip().upper().startswith("RUN") else a.idle, a.max)
            if not quiet:
                done = False
                s.raw += b"\r[POM1 SCRIPT: output not quiet after %d s]\r" % a.max
        s.wait_quiet(a.idle_run, a.max)
        stem = os.path.splitext(os.path.basename(path))[0]
        base = os.path.join(out_dir, stem)
        open(base + ".raw", "wb").write(bytes(s.raw))
        open(base + ".transcript", "w", encoding="utf-8", newline="\n").write(text_of(bytes(s.raw[mark:])))
        return stem, len(s.raw) - mark, done
    finally:
        s.sock.close()


# ---- a fake Terminal Card to check the mechanics (it knows nothing about BASIC: it echoes and answers `> `)
def fake_server(port_holder, ready):
    srv = socket.socket()
    srv.bind(("127.0.0.1", 0))
    srv.listen(1)
    port_holder.append(srv.getsockname()[1])
    ready.set()
    while True:
        c, _ = srv.accept()
        buf = b""
        c.settimeout(2)
        try:
            while True:
                d = c.recv(1)
                if not d:
                    break
                if d == CTRL_R:
                    c.sendall(b"\\\r")
                    continue
                buf += d
                c.sendall(d)                            # echo
                if d in (b"\r", b"\n"):
                    line = buf.strip().decode("ascii")
                    buf = b""
                    if line.upper().startswith("PRINT"):
                        c.sendall(line[7:].rstrip('"').encode("ascii") + b"\r")
                    c.sendall(b">")
        except OSError:
            pass
        c.close()


def selftest():
    import tempfile
    holder, ready = [], threading.Event()
    threading.Thread(target=fake_server, args=(holder, ready), daemon=True).start()
    ready.wait()
    d = tempfile.mkdtemp()
    src = os.path.join(d, "apple1_X_batch01.txt")
    open(src, "w").write('SCR\nCLR\nPRINT "== T1"\n10 PRINT 1\nRUN\n')
    ns = argparse.Namespace(host="127.0.0.1", port=holder[0], eol="cr", char_delay=0.0, idle=0.15, idle_run=0.3, max=5, enter="E000R")
    stem, n, done = run_file(src, d, ns)
    t = open(os.path.join(d, stem + ".transcript")).read()
    print(repr(t))
    ok = "== T1" in t.split("\n") or "\n== T1" in t or t.count("== T1") >= 1
    print("selftest", "OK" if ok and done else "FAILED", "(%d bytes)" % n)
    return 0 if ok and done else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("export_dir", nargs="?", help="folder with the batch files of `suite.py apple1 --export` for one version")
    ap.add_argument("--out", default=None, help="folder for the transcripts (default: EXPORT_DIR/../pom1_out)")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=6502)
    ap.add_argument("--only", nargs="*", help="only the files whose name contains one of these words")
    ap.add_argument("--enter", default="E000R", help="what to type after the reset to enter BASIC")
    ap.add_argument("--eol", choices=("cr", "lf", "crlf"), default="cr")
    ap.add_argument("--char-delay", type=float, default=0.02, help="seconds between two typed characters (default 0.02 = 50 cps)")
    ap.add_argument("--idle", type=float, default=0.6, help="quiet time after a typed line (s)")
    ap.add_argument("--idle-run", type=float, default=2.0, help="quiet time after RUN or after the last line (s)")
    ap.add_argument("--max", type=float, default=60.0, help="longest wait for one line (s)")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.export_dir:
        ap.error("EXPORT_DIR needed")
    files = sorted(glob.glob(os.path.join(a.export_dir, "*.txt")))
    files = [f for f in files if os.path.basename(f) != "INDEX.md"]
    if a.only:
        files = [f for f in files if any(w in os.path.basename(f) for w in a.only)]
    out = a.out or os.path.join(os.path.dirname(os.path.abspath(a.export_dir)), "pom1_out")
    os.makedirs(out, exist_ok=True)
    if not files:
        print("no .txt files in", a.export_dir)
        return 1
    bad = 0
    for f in files:
        try:
            stem, n, done = run_file(f, out, a)
        except OSError as e:
            print("cannot talk to POM1 on %s:%d (%s): is the Terminal Card open and listening?" % (a.host, a.port, e))
            return 2
        print("%-32s %6d bytes %s" % (stem, n, "" if done and n else "<-- CHECK: empty or never quiet"))
        bad += 0 if done and n else 1
    print("transcripts in", out, "| next: python tools/testsuite/suite.py apple1 --compare %s/*.transcript --machine V" % out)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
