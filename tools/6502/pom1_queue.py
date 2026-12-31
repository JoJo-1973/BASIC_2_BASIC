#!/usr/bin/env python3
"""Unattended queue of POM1 runs: for every row of QUEUE.csv start POM1 with the BASIC image of the version, run the paste files of a
folder through the Terminal Card (tools/6502/pom1_tcp.py), close POM1, write a line to REPORT.csv. One POM1 at a time.

QUEUE.csv (header: version,folder,out):   version = C, D, H or N; folder = files of `suite.py apple1 --export` for it;
                                          out = folder of the transcripts (as `pom1_tcp.py --out`).
    python tools/6502/pom1_queue.py C:\\B2B_runs\\apple1gaps\\QUEUE_probe.csv --probe     start POM1 for the first row, check the port, close it (nothing typed)
    python tools/6502/pom1_queue.py C:\\B2B_runs\\apple1gaps\\QUEUE_probe.csv              run the queue
    options: --pom1 PATH (default tools/emulators/external/POM1/POM1.exe)  --ram KB (preset file, default 8)
             --startup S (wait for the port, default 40)  --timeout S (per row, default 1800)  --redo  --dry-run  --port N (6502)
A row whose out folder already holds a transcript for every file of the folder is skipped (--redo runs it again).
Command line of POM1 (from its option strings, `docs/systems/emulators-results-external.md`; NOT yet tried on a real run):
    POM1.exe --preset-file <preset> --terminal --load E000:<image>    (--terminal forces the Terminal Card on; first try 2026-12-31 without it: no port, the card was not plugged) preset: `pom1-preset 1`, name, cards = terminal, ram = KB, basic = none
Seen on the first try (2026-12-31): --load writes the 4096 bytes at $E000 (log `[Mem] Binary loaded`). Not known: whether the preset file is applied (the log of that try shows the default machine with Applesoft Lite and the SD card, not the file).
If the first row fails look at <queue folder>\\<out>\\RUN.log and POM1\\logs\\pom1.log. Only the Python 3 standard library.
"""
import argparse, csv, glob, os, socket, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
IMAGES = {v: os.path.join(ROOT, "data", "sources", "apple1", "images", "apple1_%s.bin" % v) for v in "CDHN"}


def port_open(port):
    s = socket.socket()
    s.settimeout(0.5)
    try:
        s.connect(("127.0.0.1", port))
        return True
    except OSError:
        return False
    finally:
        s.close()


def preset_text(version, ram):
    return "\n".join(["pom1-preset 1", "name = b2b_%s" % version, "description = unattended test run, BASIC version %s" % version,
                      "cards = terminal", "ram = %d" % ram, "basic = none", ""])


def report(path, row):
    new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["version", "folder", "status", "seconds", "transcripts"])
        w.writerow(row)


def stop(p):
    try:
        if p.poll() is None:
            p.terminate()
            try:
                p.wait(8)
            except subprocess.TimeoutExpired:
                p.kill()
                p.wait(5)
    except Exception:
        pass


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("queue")
    ap.add_argument("--pom1", default=os.path.join(ROOT, "tools", "emulators", "external", "POM1", "POM1.exe"))
    ap.add_argument("--ram", type=int, default=8)
    ap.add_argument("--startup", type=int, default=40)
    ap.add_argument("--timeout", type=int, default=1800)
    ap.add_argument("--port", type=int, default=6502)
    ap.add_argument("--probe", action="store_true")
    ap.add_argument("--redo", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    qdir = os.path.dirname(os.path.abspath(a.queue))
    rep = os.path.join(qdir, "REPORT.csv")
    rows = list(csv.DictReader(open(a.queue, encoding="utf-8")))
    if not os.path.exists(a.pom1) and not a.dry_run:
        raise SystemExit("POM1 not found: %s" % a.pom1)
    if a.probe:
        rows = rows[:1]
    for r in rows:
        v, folder, out = r["version"].strip().upper(), r["folder"].strip(), r["out"].strip()
        if v not in IMAGES or not os.path.exists(IMAGES[v]):
            print("%s: no image %s" % (v, IMAGES.get(v)))
            report(rep, [v, folder, "NO_IMAGE", 0, 0])
            continue
        files = sorted(glob.glob(os.path.join(folder, "*.txt")))
        done = [f for f in files if os.path.exists(os.path.join(out, os.path.basename(f)[:-4] + ".transcript"))]
        if files and len(done) == len(files) and not a.redo and not a.probe:
            print("%s %s: all transcripts exist, skipped" % (v, folder))
            report(rep, [v, folder, "SKIPPED", 0, len(done)])
            continue
        preset = os.path.join(qdir, "preset_%s.txt" % v)
        cmd = [a.pom1, "--preset-file", preset, "--terminal", "--load", "E000:" + IMAGES[v]]
        tcp = [sys.executable, os.path.join(HERE, "pom1_tcp.py"), folder, "--out", out, "--port", str(a.port)]
        if done and not a.redo and not a.probe:      # resume: only the files without a transcript
            tcp += ["--only"] + [os.path.basename(f)[:-4] for f in files if f not in done]
        print("%s: %s\n   then %s" % (v, " ".join(cmd), " ".join(tcp)))
        if a.dry_run:
            continue
        if port_open(a.port):
            print("port %d is busy: another POM1 (or Emma) is running. Close it." % a.port)
            report(rep, [v, folder, "PORT_BUSY", 0, 0])
            return 1
        os.makedirs(out, exist_ok=True)
        open(preset, "w", encoding="utf-8", newline="\n").write(preset_text(v, a.ram))
        t0 = time.time()
        status = "ERROR"
        p = subprocess.Popen(cmd, cwd=os.path.dirname(a.pom1))
        try:
            ok = False
            while time.time() - t0 < a.startup:
                if p.poll() is not None:
                    status = "POM1_EXIT_%s" % p.returncode
                    break
                if port_open(a.port):
                    ok = True
                    break
                time.sleep(1)
            else:
                status = "NO_PORT"
            if ok:
                time.sleep(3)
                if a.probe:
                    status = "PROBE_OK"
                else:
                    with open(os.path.join(out, "RUN.log"), "w", encoding="utf-8") as lg:
                        try:
                            rc = subprocess.run(tcp, stdout=lg, stderr=subprocess.STDOUT, timeout=a.timeout).returncode
                            status = "OK" if rc == 0 else "TCP_EXIT_%s" % rc
                        except subprocess.TimeoutExpired:
                            status = "TIMEOUT"
        except Exception as e:
            status = "ERROR %s" % str(e).replace(",", " ")
        finally:
            stop(p)
        n = len(glob.glob(os.path.join(out, "*.transcript")))
        sec = int(time.time() - t0)
        print("%s %s: %s (%d s, %d transcripts)" % (v, folder, status, sec, n))
        report(rep, [v, folder, status, sec, n])
        time.sleep(3)
    print("Report: %s" % rep)
    return 0


if __name__ == "__main__":
    sys.exit(main())
