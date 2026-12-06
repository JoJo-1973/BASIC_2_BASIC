# Apple I BASIC test suite

**Since 29/11/2026 the cases live in `tests.json`, run by the common driver** (see `tests/PROCEDURE.md`):

    python tools/testsuite/suite.py apple1 --tests        # the cases, on the four versions C, D, H, N
    python tools/testsuite/suite.py apple1 --examples     # the examples of data/apple1.py, version by version

`tests.json` holds the 83 cases (converted on 29/11/2026 from the old `basic.suite` and its runner `runsuite.py`, both deleted on 6/12/2026).
New cases go only into `tests.json` (format and flags: `tests/PROCEDURE.md`). The expected results come from our own 6502 emulator
(**INFERRED**); a clean comparison with what POM1 prints makes them **TESTED**.

**POM1 with the common driver:**

    python tools/testsuite/suite.py apple1 --export tests/apple1/pom1 --machine D [--batch 4]
    python tools/testsuite/suite.py apple1 --compare "tests/apple1/pom1/D_out/*.transcript" --machine D

## Checking on POM1 by hand

1. `--export` writes text files to paste (12 cases each, `--batch N` changes it; cases that change HIMEM/LOMEM, flag `reinit`, get one
   file each; cases that crash our emulator, status `CRASH`, are not exported; see `INDEX.md` in the export folder).
2. In POM1 load the BASIC image of that version (File > Load Memory), enter it (`E000R`), paste one file, wait for the prompt `>`.
3. Copy the text of the screen into a file (`D_out/batch01.transcript`) and repeat with the next file. Every case starts with a marker
   line `== ID`: a long batch scrolls off a 24-line screen, so use fewer cases per file (`--batch 4`) if the first ones are lost. After a
   `reinit` file, re-enter BASIC at `E000R`.
4. `--compare` prints PASS/FAIL per case.

Output lines longer than 40 characters wrap on the POM1 screen: the suite keeps them short.
The machine's `verified` flags in the database change only when the user decides, after a clean run.

## Automatic run through the Terminal Card (POM1 1.9.8, 1-4/12/2026) - tried on C, D, H, N

The Terminal Card of POM1 listens on TCP port 6502 (panel "P-LAB Terminal Card", "Listening on port 6502"): it sends what the Apple 1
prints and injects typed keys. `tools/6502/pom1_tcp.py` uses it instead of the paste and the hand-copied screen:

    python tools/testsuite/suite.py apple1 --export tests/apple1/pom1 --machine D --batch 4
    (POM1: load the BASIC image of the version once with File > Load Memory, open the Terminal Card)
    python tools/6502/pom1_tcp.py tests/apple1/pom1/D --out tests/apple1/pom1/D_out
    python tools/testsuite/suite.py apple1 --compare tests/apple1/pom1/D_out/*.transcript --machine D

Per file it sends Ctrl-R (reset) and `E000R`, types the lines (output must go quiet after each, longer after RUN) and writes
`.transcript` (read by `--compare`) and `.raw`. `python tools/6502/pom1_tcp.py --selftest` checks the mechanics on a fake server.
The first real run is a check of the script itself: try one file (`--only batch01`), compare the transcript with the screen.

Run of 2-4/12/2026 on POM1 1.9.8 (BASIC image of the version loaded by hand, one `--out` folder per version, reports `pom1/*_report.md`):
C PASS 62, D PASS 61, H PASS 58, N PASS 60, no timeouts. Notes:
- After Ctrl-R the Apple 1 comes back to the BASIC prompt, not to the monitor: `E000R` is read by BASIC and prints `*** SYNTAX ERR`
  (before the transcript starts; harmless: every case begins with SCR and CLR).
- Version N: `HLIN 1,10 AT 5` at the end of a batch (UND7) once sent POM1 into `*** SD CARD OS 1.3` and every later line answered
  `I/O ERROR`; the cases lost (UND8, MEMF, ERR1) were rerun from `pom1/N_rerun/` (`--out pom1/N_rerun_out`) and UND7 alone did not
  reproduce it. `--compare` accepts both folders (a later transcript overrides an earlier one).
- Observations (flag `"observe": true` in `tests.json`, no fixed expected result because the result depends on the RAM content, which
  is zero in our emulator): UND2 (`PRINT HIMEM`, D and H: emulator 0, POM1 -1), UND3 (`PLOT 10,20` + `OFF`, H: emulator nothing, POM1
  `>32767 ERR` twice), ERR11H (`PLOT 10,50`, H: POM1 `>32767 ERR`). In every other case emulator and POM1 agree.
- PowerShell does not expand `*.transcript`: `suite.py` expands the wildcards itself since 4/12/2026.
