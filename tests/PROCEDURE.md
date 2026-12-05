# Test suites for the dialects: one procedure

Owner: the chat "Test e verifica esempi". The chats of the dialects send it requests (cases to add, examples to check) and do
not write runners or test files of their own. Common driver: `tools/testsuite/suite.py`; one backend per emulator in
`tools/testsuite/backends/<dialect>.py`; cases and context in `tests/<dialect>/`.

## What the suite does
1. **Examples**: `python tools/testsuite/suite.py <dialect> --examples [--report FILE]` runs every entry of `EXAMPLES` in
   `data/<dialect>.py` on the backend. A listing (last line numbered) gets `RUN` appended. Outcome per example:
   - OK: the machine-readable `expected` (screen lines, optional last line `e/line`) matches; a trailing `…` means "prefix".
   - DIFFERENCE: it does not match. Report it to the chat of the dialect; do not edit the example.
   - NO EXPECTATION: `expected` is prose; the result is printed to be read by a person.
   - NOT TESTABLE: with the reason (key press needed, external device, text not typeable on the machine).
     A crash of the interpreter (status CRASH) is a result, not "not testable": NO EXPECTATION when the expected text is
     prose, DIFFERENCE otherwise.
   - MANUAL: a syntax form, nothing to run.
2. **Cases**: `--tests [FILE] [--report FILE]` runs `tests/<dialect>/tests.json` (format in the docstring of `suite.py`):
   features, errors, edge cases. Outcome per case: PASS / FAIL / INFO (an observation: no expectation, the result is shown) /
   SKIP (the backend cannot inject keys or has no such machine). Every case names its `source` (FEATURES, ERRORS,
   ENTRY_ERRORS ... of `data/<dialect>.py`): an expectation is written only where the data states the observable result;
   otherwise the case is an observation. Optional fields: `keys`, `machine` (a variant in `Backend.machines`), `status`
   (expected status when it is not OK, e.g. `SYNTAX`), `max_steps`.
   Optional `machines` (a list): the case runs once on each variant (Apple I: the versions C, D, H, N), reported as `ID [C]`.
   A backend whose dialect has several layers in one data file declares `data_file` and `example_layers`: the examples
   of a version are those of its stack of layers, the most specific layer winning per entry, and an entry removed by a
   layer (REMOVE) loses the examples inherited from below. Keys are then prefixed by the version (`D: SGN #1`).
3. Examples that depend on the previous one (state carried over) are listed in `tests/<dialect>/examples_context.json`;
   key presses for examples that wait for input, taken from the description of the example, in
   `tests/<dialect>/examples_keys.json`.

4. **Reference emulator**: `--export [DIR]` (default `tests/<dialect>/reference/`) reads `tests/<dialect>/reference.json`
   (the examples and cases to compare) and writes, for each, the program as a file the reference emulator loads
   (`backend.export_program`; ZX80: a `.o` file, the bytes the ROM SAVE routine would send, checked by loading it back) and a
   row of `CHECKLIST.md` (file, program, lines to type, keys, our result, an empty column). The user runs them on the
   reference emulator (ZX80: EightyOne, ZX80 with the 4K ROM, RAM as in the row) and reports `same` or what is shown (an item of
   `reference.json` may carry `"done": "same (date)"`: the checklist then shows it as already compared; an example that depends on
   the previous one, `examples_context.json`, is exported with the lines of the previous ones); only
   then the user sets `verified`. A difference is a fault of our emulator until shown otherwise: fix the backend.

5. **Paste export** (`backend.paste = True`: Apple I / POM1, which loads no files; Dartmouth / DTSS-Win, `paste_only`: no paste at all, programs loaded with OLD):
   `suite.py apple1 --export [DIR] [--machine V] [--batch N]` (default `tests/apple1/pom1/`, every version, one folder each,
   12 cases per file) writes the cases of `tests.json` with a screen expected as text batches and `INDEX.md`; each case
   starts with `SCR`, `CLR` and the marker line `PRINT "== ID"`. A case with flag `reinit` (changes HIMEM/LOMEM) has a file
   of its own. Left out, and listed in `INDEX.md`: cases that crash our emulator (status CRASH), that depend on another
   case (`after`) or are observations. The user pastes one file into POM1 (after `E000R`), copies the whole screen into a
   transcript file, and runs `suite.py apple1 --compare TRANSCRIPT... --machine V`: PASS / FAIL per case, and the cases
   missing from the transcripts. A long batch scrolls off the screen: use `--batch 4`. Results INFERRED until the user sets `verified`.
   Apple I: only the cases are exported, not the examples of `data/apple1.py`. Since 1/12/2026 `tools/6502/pom1_tcp.py` can run the files through the Terminal Card of POM1 1.9.8 (TCP 6502) and write the transcripts itself (see `tests/apple1/README.md`; not yet tried on POM1). Dartmouth (`paste_from_examples`): the examples of
   `data/dartmouth.py` instead of `tests.json`, one file per example named Tnnn (no extension, CR LF), `--machine` optional
   (the edition), `--compare LOG` reads the log of the DTSS-Win session (Print) and finds the cases by the name Tnnn typed at OLD PROGRAM NAME-- (or a transcript file named Tnnn.txt); the numbering follows the
   order of the examples, so export and compare must use the same data (`INDEX.md` gives the key of every Tnnn). A line `...` in
   an expected text stands for any number of lines; blank lines and trailing blanks are ignored, leading blanks count.

## Rules
- Results are INFERRED. Only the user sets `verified`, after comparing with a reference emulator or the real machine.
  Examples written by Claude have `verified` = 0.
- The suite only reads and reports: it never writes the database, `data/*.py` or the site. Tests on temporary copies only.
- **Calibration before use**: a new backend must first reproduce results already verified elsewhere (ZX80: the RANDOMISE/RND
  sequences of the examples, which match). Record the calibration in the readme of its tools folder.
- Differences between emulators live only in the backend: `run_case(lines, keys, max_steps, machine)` and
  `split_screen(result)`; `supports_keys` says whether key presses can be injected, `machines` lists the variants
  (first = default; `machine` is passed only when a case asks for one). Everything else (parsing of examples, comparison, report) is common.
- A new dialect = one backend file + one row in `BACKENDS` + `tests/<dialect>/`. Do not copy `suite.py`.
- Each backend states what it cannot do (timing, video, tape, RAM size) so that "NOT TESTABLE" is explained.

## Manual backends (FX-700P)
For a dialect with no emulator that runs the real ROM, `Backend.manual = True`: `--examples`, `--tests` and `--export` refuse
to run ("manual backend"). The cases keep the same JSON format (`tests/<dialect>/tests.json`); the person types them by hand
on a simulator or on the real machine and gives the results back.
1. **Sheet**: `suite.py <dialect> --sheet [DIR] [--only cases|examples]` (default `tests/<dialect>/sheet/`) writes `SHEET.md`
   (printable) and `SHEET.csv` (utf-8 with BOM, delimiter `,`). Columns: id, part, title, needs, steps (what to type, key by
   key, with the one-key abbreviations of the machine), keys (answers to INPUT), expected, how_to_read, source, and three empty
   ones to fill: observed, where, note. Items: first the cases, then the examples with a machine-readable `expected`
   (`covers` in a case replaces the example it supersedes). Each sheet starts with the start state (clear memory, mode, display
   conventions).
2. **Case fields used here**: `kind: "instrument"` (the result is a tape file read on a computer, not on the display), `covers`,
   `topic`, `title`, `steps` (overrides the generated steps), `read` (how to read the one-line display), `needs`, `note`;
   `expected` is a string or a list of displays; absent = observation.
3. **Results**: `suite.py <dialect> --results FILE [--report F]`, FILE = CSV (`,` or `;`) or JSON (list of objects) with `id`,
   `observed`, `where`. Reading conventions: ` | ` separates successive displays, `(empty)` is an empty display, `error N` an
   error (`ERR 7 P0-10` is accepted). `where` is classed as **simulator** (PokecomGO2), **real machine** or **other**
   (also when missing: a warning). Outcome per item and origin: OK / DIFFERENCE / OBSERVED (no expected) / NOT RUN; ids not in
   the sheet are reported as UNKNOWN. The report also lists where simulator and real machine disagree, and the cases that are OK
   on the real machine ("the user may set verified"). Exit code 1 if there is a DIFFERENCE.
4. **Status**: simulator results stay INFERRED with the note "simulator"; real-machine results stay INFERRED too: only the
   user sets `verified`. The suite writes nothing into the data; a DIFFERENCE goes to the chat of the dialect.

## State of the dialects
| Dialect | Backend | Notes |
|---|---|---|
| ZX80 | `backends/zx80.py` (real ROM in `tools/z80/emu_z80.py`) | calibrated; INPUT answers injected at EDC-2 (characters, not the key matrix); machines `16K` ($4000-$7FFF, default) and `1K` (mirrored); run of 29/11/2026 on `data/zx80.py` md5 e4d070d7: examples 52 OK, 0 DIFFERENCE, 20 NO EXPECTATION, 1 NOT TESTABLE (LOAD, tape), 4 MANUAL; `tests.json` 70 cases: 56 PASS, 14 INFO, 0 FAIL; the screen is read after the report (MAIN-5) or, when there is none, after the automatic listing |
| Apple I | `backends/apple1.py` (own 6502 emulator `tools/6502/`, images built in memory from `data/sources/apple1/`) | ported 29/11/2026: machines C, D, H (Huston), N (Nelson); the screen is the normalised output stream (no report codes); `tests/apple1/tests.json` = the 83 tests of `basic.suite` converted (flag `crash` -> status CRASH, `reinit` kept for POM1): 258 runs, 258 PASS, the same results as `runsuite.py` (C 66, D 66, H 63, N 63). Examples of `data/apple1.py` by version (after the fixes of the Apple I chat): 150 OK, 0 DIFFERENCE, 62 NO EXPECTATION, 90 MANUAL. Expectations INFERRED from our emulator; never run on POM1. POM1 export and comparison ported (`--export`, `--compare`, 29/11/2026; see "Paste export"); `runsuite.py` and `basic.suite` are superseded and kept only as history |
| Dartmouth | `backends/dartmouth.py`, **paste_only** (no emulator; DTSS-Win by hand: no paste, programs are typed or loaded with OLD) | ported 29/11/2026: `--export` writes the unverified examples of editions 1-3 (editions are the machines `1`, `2`, `3`; same program once; verified ones left out) as the files T001..T050 for DTSS-Win (upper case, CR LF; byte-identical to those of `tools/dartmouth/make_tests.py`, superseded) and `INDEX.md` with the three lines to type per test (`old`, the file name, `run`; no RUN.TXT); the whole session is saved with the Print of DTSS-Win into one log and `--compare LOG` reads it (format of `data/sources/dartmouth/DTSS-Win_LOG_sample.txt`: block at `OLD PROGRAM NAME--Tnnn`, output after the heading that follows `run`, up to `TIME n SECS.`; no READY. after OLD; lower case echo of the commands ignored; blanks compared collapsed). PASS / FAIL / OBSERVED. Expectations INFERRED from the manuals; the INPUT example is typed by hand (observation). Programs and file names must be UPPER CASE (a lower case program line gives ILLEGAL INSTRUCTION / ILLEGAL NUMBER). Every program needs an END (the simulator sends no end-of-message code: without it the log shows ten ILLEGAL NUMBER with a garbled line number, which the reader replaces by one line `[END MISSING: ILLEGAL NUMBER repeated]`); the export refuses a program without END. Cases: `tests/dartmouth/tests.json` (29/11/2026): 47 error cases (+ the measure series), one per row of ENTRY_ERRORS_1 (31, edition 1; edition 2 inherits) and ENTRY_ERRORS_3 (16, edition 3), a program for each with the expected message and `IN line` (INFERRED: written by Claude, the line numbers are guesses where the data gives none); `"errors": true` = compile-time messages, only the first one is compared (at most 10 per compilation), `"no_end": true` = the missing END, no `screen` = observation; after the run of 30/11/2026 the expected texts of the cases were updated from the DTSS-Win log (`screen: []` = nothing printed). Measure series (observations, limits from the manual [2] p. 55): `E1 DIM: size n` (n = 1000..2000, DIMENSION TOO LARGE at about 1500 elements) and `E1 PRINT: labels n` (150, 170, 230; TOO MANY LABELS at about 175), 8 more cases; second round (30/11/2026, appended so that T001..T101 keep their names): `E1 DIM: size 2500/3000/4000` and `E1 PRINT: n labels of 30 chars` (n = 15, 20, 25, 40); 62 cases in all. Run-time errors keep their whole output, with a line `...` where the run goes on. Names T051..T097 follow the examples. Run on DTSS-Win 30/11/2026 (logs of the user, `tests/dartmouth/CHECKLIST.md`): 101 tests, 52 PASS, 31 FAIL, 18 OBSERVED; the reader accepts `OLD PROGRAM NAME--Tnnn` and `OLD Tnnn`; `--compare ... --report FILE` writes the checklist. The examples of edition 3 (ids `3: ...`) use features that the February 1965 compiler of DTSS-Win lacks: when their result differs they are reported NOT TESTABLE, not FAIL (`not_testable` in the backend). The logs must be read with the same `data/dartmouth.py` that produced the files (the names Tnnn follow the examples: a new example shifts them); run of 30/11/2026, second pass included: 4 FAIL, 8 NOT TESTABLE, 15 OBSERVED, 79 PASS. Third round (30/11/2026): 48 observation cases M*/F* (messages of the object code of BASICCOMPILER.TRU decoded by the Dartmouth chat: SUBSCRIPT, LOG, power, DIVISION, OVERFLOW/UNDERFLOW, GOSUB depth, INPUT retype, TOO MANY LOOPS 1..12, NOT MATCHED WITH FOR, ILLEGAL RELATION/FORMULA/CONSTANT/INSTRUCTION, UNDEFINED FUNCTION, PROGRAM TOO LONG 300/600/1000, TOO MUCH DATA 100..1000, malformed forms), 110 cases; PROGRAM OVER TIME LIMIT (TEST mode): see tests/dartmouth/test_mode/PROCEDURE.md. Result of 1/12/2026 in that file: message `PROGRAM OVER TIME LIMIT. TEST ABORTED IN  10`, 1 MINS. 4 SECS. The program was `10 GO TO 10` (in the first logs PIE*** held that loop; with the real library sample TEST prints CONGRATULATIONS. YOUR PROGRAM WORKS., TIME 1 SECS.). Last round of 1/12 (T220..T237): ids L1..L4 to tell lines, distinct constants and repeated constants apart for PROGRAM TOO LONG / NO END INSTRUCTION. Results (log of 1/12/2026): L1 30/50/60/70/75 PRINT lines with distinct constants all run; L2 `PRINT 1` repeated 78 and 100 lines run, 240/241/300 give PROGRAM TOO LONG; L3 DATA with repeated values 30/60 run, 100/120 give NO END INSTRUCTION; L4 DATA with distinct values 60 runs, 70/75/80 give NO END INSTRUCTION. Final round of 1/12/2026 (T238..T263, ids N1..N4): PRINT lines with the same constant run up to 239 (T245; with END 240 lines) and fail at 240 (L2); distinct constants run up to 75 and fail at 76 (T246); DATA with distinct values runs up to 64 (T258) and gives NO END INSTRUCTION from 65 (T259); DATA with repeated values: 60 runs, 65..95 give NO END INSTRUCTION and 61..64 run (T264..T267, ids N5): the DATA limit is 64 values, distinct or not. In the log T243 was interrupted by a command typed too early (WHAT?) and run again: the reader takes the second run. Checklist: 83 PASS, 2 FAIL, 8 NOT TESTABLE, 174 OBSERVED. Round of 1/12/2026: TOO MANY LOOPS 13..15, PROGRAM TOO LONG 238..242, TOO MUCH DATA 5000/5200 (replaces 100..1000), DIM 3500; 2nd round: ENDXYZ, GOSUX, RETXYZ, line numbers 10000/10001; 3rd round of 1/12 (RND, number format, functions and power, DIM limits): ids R*, F*, P*, D*. Consolidated message of 1/12 (replaces the earlier ones): GOSUB depth hypothesis 161, FOR in sequence 26/27, DATA constant of 17 characters, malformed LET, PROGRAM TOO LONG 78..100 lines and 149..151 constants, DIM 2500/3000/4000 with 3 lines. Run of 1/12/2026 (T001..T216, `CHECKLIST.md` regenerated): 83 PASS, 2 FAIL (END #1, ↑ #1: examples of the Dartmouth chat), 8 NOT TESTABLE, 122 OBSERVED; T215 (DIM 3000, 3 lines) not run (T205 typed twice); T128 (LET 1.2.3), T160 (DATA 5000) and T171/T172/T181 (large integers) sent the simulator into OVERFLOW loops or corrupted it, T161 ran after the corruption: to be repeated after a restart. Repeated one by one with a restart (1/12/2026): T128 (LET X=1.2.3) loops on OVERFLOW IN 0 (no ILLEGAL CONSTANT), T160 (DATA 5000 values) again ILLEGAL NUMBER IN 01000 repeated and corrupted memory, T161 (5200) prints nothing, T215 DIMENSION TOO LARGE; T171 split by hand (OV1..OV3): PRINT 999999999 prints 999999999, PRINT 1000000000 and PRINT 1073741823 loop on OVERFLOW IN 0 (an integer constant of 10 digits overflows, T172 and T181 loop likewise). Those three programs are now cases T217 (999999999), T218 (1000000000), T219 (1073741823) of the suite; their results (from the user's logs OV1..OV3) are in `tests/dartmouth/CHECKLIST.md`; the transcript file was deleted on 1/12/2026, as were never kept the other logs (the logs of the user are not stored in the project). The export was regenerated: every Tnnn changed (the example END #2 was added), so `tests/dartmouth/CHECKLIST.md` (run of 30/11/2026) belongs to the previous numbering. The FAIL go to the Dartmouth chat as DIFFERENCE (INFERRED expectations written by Claude). Renumbering of 1/12/2026 (evening): the Dartmouth chat set verified = 1 on the examples that were PASS (`_apply_verified_20261201()` in `data/dartmouth.py`), so they left the export and every Tnnn changed: the export now has 236 programs (T001..T236; 1/: 213, 2/: 0, 3/: 23) and `INDEX.md` is the key. The 23 logs read so far (numbered T001..T267 with the old export) were converted to the new names by example id (blocks of the 31 examples that left the export dropped; old T023 `1: SQR #1` became T062 `E3 SQR: SQR_NEGATIVE`, same program); `CHECKLIST.md` now counts 52 PASS, 2 FAIL, 8 NOT TESTABLE, 174 OBSERVED, 236 tests (the 43 error rows verified in the data are still exported as cases of `tests.json`). Any new log must use the new names. GOSUB case M9: the last number printed is 1 + the maximum depth (162 printed = 161 nested GOSUB, hypothesis 161 confirmed). Probes T237..T242 (cases Q1/Q2/Q3, appended: names unchanged) for the two open differences (no END, DATA beyond 64 values): T237..T240 typed on DTSS-Win 1/12/2026 (T237 looped on OVERFLOW: 10 digit constant; with 65 values the errors of other lines are not printed, only NO END INSTRUCTION; with 64 values they are), T241, T242 and T243 (`10 PRINT "ABCDEFGHIJKLMNOP"`, suggested by the GE-235 chat) typed on DTSS-Win: ten ILLEGAL NUMBER IN 5 / 0 / 0: the number is the line number of the text without its first character (75 -> 5, 10 -> 0); the emulator with --dtss-win does not reproduce T238/T239 (FOO error printed, normal close). Emulator run (GE-235 chat, 1/12/2026): `tests/dartmouth/EMULATOR_COMPARE.md` (227 of 243 tests identical to DTSS-Win after the fourth run, log `tests/dartmouth/emulator/LOG_EMU_T001_T243.TXT`; remaining differences: programs without END, TOO MUCH DATA extra on T238/T239, loops and 5000/5200 DATA; T092 included once typed on DTSS-Win with ABC: accepted as a number, 1.12271 E-5, same as the emulator; differences: programs without END, DATA beyond 64 values, 5000/5200 DATA, T114 not run, INPUT echo). |
| Altair 1.0 / 8K 2.0 | none | delivered by the Altair chat (29/11/2026): no tests; examples in `data/altair.py` (EXAMPLES 1.0, EXAMPLES2 2.0), all INFERRED from the listings. Needs an 8080 emulator with an 88-SIO serial port: output captured from the serial stream (no screen), tapes in `data/sources/altair/` (1.0 raw image from 0000H; 8K 2.0 MITS blocks, reader in `tools/8080/mklst20.py`), start-up questions to answer (MEMSIZ / WANT SIN-COS-ATN; MEMORY SIZE / STRING SPACE / WANT SIN-COS-TAN-ATN), front-panel bit 6 open |
| FX-700P | `backends/fx700p.py`, **manual backend** (nothing runs: no emulator with the ROM) | added 29/11/2026: `tests/fx700p/tests.json` 29 cases (26 to type + 3 instrument) from `OPEN_QUESTIONS`; sheet `tests/fx700p/sheet/` (81 items: 29 cases + 52 examples with a machine-readable expected; 24 examples have only prose and are left out). No result observed yet. The simulator PokecomGO2 is not evidence (see "Manual backends") |
| Others | none | |

## Open on ZX80 (run of 29/11/2026)
- Closed by the ZX80 chat (data md5 1a5cf399, verified 0): NEXT #2 is now `10 LET I=1 / 20 NEXT I` -> 1/20 (OK), POKE #1
  sets A=17000 (OK), NEW #2 has no apostrophe (now runs: NO EXPECTATION, see the next point).
- Screen reading (done 29/11/2026, in the backend): after a report (MAIN-5) the display file is read at MAIN-EXEC; without a
  report (LIST, NEW, program lines, a restart) it is read after the automatic listing, at LINE-DONE, with an empty report.
- Closed by the ZX80 chat (data md5 e4d070d7, verified 0): LIST #1 is now self-contained (`LIST 20` on three lines: all listed,
  line 20 marked with `>`), USR #1 calls a 4-byte routine at 17000 (OK). Still to compare with a reference emulator: these two
  examples and LIST with the current line below the screen (case `obs-list-offscreen`: `LIST 280` on 30 lines lists 90-300).
- When memory is full the report line shows only what fits: `GO SUB` recursion gives ERR_NR 4 and PPC 10 in memory but
  "4/1" on the screen (1K and 16K). Cases `obs-gosub-1k`, `obs-gosub-16k`: to compare with a reference emulator.
- Not modelled: the key matrix and the K/L modes (`zx80_keys.py`), timing, tape, the TV picture.

## Open on Apple I (run of 29/11/2026)
- PRINT #3 and HIMEM=/LOMEM= #1: fixed by the Apple I chat in `data/apple1.py`; now 150 OK, 0 DIFFERENCE.
- `basic.suite` is frozen at the 83 converted tests: new cases go only into `tests.json`. The POM1 batches now come from
  `--export` (checked: the files are identical to those of `runsuite.py export`, and a transcript made by pasting a batch into
  our emulator compares PASS). Never run on POM1 itself: to do by the user.

## Apple I on POM1 (run of 2-4/12/2026)
C PASS 62, D 61, H 58, N 60 (all PASS); 7 runs left as observations (UND2 D/H, UND3, ERR11H): the result depends on the RAM content. A case with `"observe": true` is exported to POM1 even without an expected result and is reported OBSERVED. Details: `tests/apple1/README.md`.
