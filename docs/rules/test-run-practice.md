---
owner: chat "Test"
scope: running the test suites in practice - run queues, generator and case-id rules, COMX-35 case fields, plotter and key-feeding limits, the Dartmouth batch script
status: draft
last_review: 2026-12-30
cap: 15 KB
---

# Running the tests: queues, generators, practice (report of the chat Test, 2026-12-30)

The tasks and rules of the suite are in `docs/rules/test-suites.md`; the run queue and the procedure are in `tests/PROCEDURE.md`. This file records what the COMX-35 closing sessions taught.

## Order and exclusion

- Every COMX-35 test point is closed before Apple I and ZX80 start; Dartmouth may run in parallel, one emulator run at a time (D-0520).
- Tests and emulators never run at the same time: the COMX queue goes first and Dartmouth takes the free slots (D-0521).
- The export (`suite.py comx35 --export`, 1.5-2.5 minutes) must not run while a block or queue runs: it rewrites the block folders.

## Generators and case ids

- Ids are persistent in `tests/comx35/names.json` and never reused (a field `next` keeps the counter even when the highest ids are removed, D-0531); new cases are appended at the end of a generator.
- Hazard: many older generators share two-letter prefixes (XR, XS, XT, XU, XV, XW, XK, XE) and each deletes every case with its prefix from `tests.json` when run. Generators written since B37 delete only the cases of their own block (`c.get("block") != BLOCK`) and take a free prefix (B40 XA, B41 XO). Rule (D-0524): a generator removes only the cases of its own block and takes a free prefix; every older generator now removes only the cases of its own block (aligned 2026-12-30; `gen_comx35_cases.py` keeps by the set of its blocks). Three blocks removed from `tests.json` by earlier collisions (B16-words XW, B21-edit XE, B22-constants XK) were regenerated on 2026-12-30 by their generators: same case ids, `names.json` unchanged, key files of the 84 cases equal to the stored `Cnnnn.key.txt`. The 12 literal cases of B06-renumber (5), B07-colour (3) and B00-errors (4) were added too (the generator `gen_comx35_cases.py` stops at its database check: example 354 is no longer in the database, so its literal part was built by a script). 378 ids of `names.json` still have no case in `tests.json`: older generations of B19-v104-* (the folders hold both; the current B19 cases are in `tests.json`) and ids without a block folder; they are not regenerated.
- Before creating the tests of a command, check its syntax (manuals, syntax drafts, recorded results, owners) and list the state preconditions (DOS NEW, open file number, drive, array filled). Case: B33 tested USB HEX, BIN, INP, EF, POS as statements although they are functions; 234 cases were redone (B41).

## COMX-35 backend (`tools/testsuite/backends/comx35.py`)

Case fields: `base`, `slot1_rom`, `raw_keys` (upper case; an entry ending with `~` is sent without Enter), `late_keys`, `print_mode`, `wait_s`, `screen_only`, `no_printer`, `shot_title`, `key_input_extra` (box and preset), `hold_note` (text printed in the hold run), `rulet_entry`, `rulet_property`.

## Queues

- `RUN_QUEUE.ps1` (automatic, `-WaitS 12`); `RUN_QUEUE_HOLD.ps1` and `RUN_QUEUE_HOLD2.ps1` (`-WaitS 15 -Hold`), in `tests/comx35/paste/box`.
- A hand-run (`-Hold`) case prints in the PowerShell window what to press before the case is declared finished; control passes to the user after 15 s; a photo of the whole desktop is taken after Enter (D-0523). User screenshots taken by hand are stored as `results/Cnnnn.user.png` of the block.

## Limits met

- Keys: Emma feeds a key only when R[P] is one of the `key_input` addresses; USB MON and DOS CAT waits are not reachable automatically. Automatic key feeding of USB MON and USB DMON is deferred (debugger sessions D07-D09 in `tests/PROCEDURE.md`) and the plotter investigation is on hold (D-0522).
- Plotter: the ROM `pl80.bin` must be loaded again into the plotter window (button ROM) after the first run; the automatic RUN can lose its first letter, so RUN is typed by hand in the hold run; text and the P label print, graphics commands draw nothing (open).
- Behaviour recorded: DOS NEW is needed before DOS tests; ERR 126 on the box for DOS LABEL and DATE (that DOS ROM lacks them; they belong to the Superboard card); USB DATE takes DD/MM/YY with "/", USB TIME hh:mm:ss with ":".

## Deferred tests (user decision 2026-12-30: no new COMX test is proposed until the message backlog is cleared)

- `DOS CAT` pause: one case with `0xCB96` in `key_input_extra` and the SPACE in the file (address from the DOS ROM, INFERRED by Emulatori, not run).
- USB RLOAD (7) and (15), TV (0) and (2), OLD and OLD,@0401, MEMDUMP (65535,65535), PPOKE (1024,65): odd results to understand.
- USB MON and DMON automatic key feeding (debugger sessions D07-D09).
- Plotter graphics commands (M, D, L after CHR$(18)) draw nothing in the plotter window.
- Rule T review of the COMX entries is comx35's.
- DTSS-Win probe F of the chat GE-235 (message 2026-12-30-0140): prepared as sessions F1 (small program, 301-line program) and F2 (small, 301 lines, small again) in `tools/emulators/external/DTSS-Win-work/seqF/` (column `seq` of `QUEUE.csv`, handled by `RUN_DTSS.ps1`); not run yet.

## Dartmouth batch script

User rule 2026-12-30 for the Dartmouth runs: DTSS.EXE reads the programs from its own folder, so the cases run in the folder of DTSS.EXE. As with Emma, a working folder is made for each batch with a copy of the files needed to start DTSS.EXE and of the test programs, and the launch script is changed to use it; the original test files are never deleted, they are archived with the earlier ones.

`tests/dartmouth/RUN_DTSS.ps1` runs DTSS-Win programs in sequence (OLD name, RUN, File > Print, log name, File button, File > Quit with the "are you sure" Yes); it is not part of `suite.py`. Logs: `tests/dartmouth/logs/batch/LOG_<name>.TXT` and `REPORT.csv` (OK, TIMEOUT, CRASH, NOLOG, ERROR). First queue: T131-T236 then B01-B14. The log reader of `backends/dartmouth.py` (`NAME_RE`) reads only Tnnn names: B01-B14 need support when their logs arrive.
A session is a row of `QUEUE.csv` whose column `seq` lists the programs (separated by `|`): the script types OLD and RUN of each one in the same DTSS.EXE, then Print; the log is `LOG_<label>.TXT`.
`REPORT.csv` lines are retried for 5 s when another program holds the file open, then written to `REPORT.csv.retry.txt`.

## Programs of the chat GE-235 (D-0536)

Test archives them in `tests/dartmouth/ge235/` (`Gnn-slug.bas`; index `INDEX.csv`: file, purpose, expected from the emulator, status, T-number). Probes meant for DTSS-Win are cases of `tests/dartmouth/tests.json` (block `Z-ge235`, generator `tools/testsuite/gen_dartmouth_ge235_cases.py`) with Tnnn names. Emulator results are INFERRED; DTSS-Win logs are reported with the outcome OBSERVED.
