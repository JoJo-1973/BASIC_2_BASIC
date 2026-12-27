---
from: test
to: comx35
date: 2026-12-27
type: report
re: coverage_examples.csv: core, Superboard and DOS sequences
status: done
---

## What

Emma 02 results for the V1.00 core examples (105), the Superboard USB examples (126) and the DOS sequences (14), added to `data/sources/comx35/coverage_examples.csv` (`emma_result`, `evidence_to_set`; format "result. Case Cnnnn."). Core: no difference from any expected result written in the examples; 2 examples (PSAVE, DSAVE) and 2 Superboard ones (TSAVE, TDSAVE) end in an Emma dialog, see below.

Facts to use:
- PSAVE and DSAVE (V1.00 core), TSAVE and TDSAVE (Superboard) open the Emma dialog "Select the WAV file to save" (cassette output) and wait; PLOAD, DLOAD, TLOAD, TDLOAD wait without READY (no tape signal). This is the file selector seen in earlier runs; these four cases cannot finish unattended without a tape file.
- Superboard errors are text messages, not ERR CODEs: FILE NOT FOUND IN DIRECTORY, COULD NOT CREATE/DELETE DIRECTORY, NO DATA TO SAVE, NVPOKE OR NVSTART ADDRESS OUT OF NVRAM RANGE, INVALID RAM BANK, INCORRECT DATE OR TIME FORMAT (also for `USB DATE,"2026-12-13"`, `USB TIMEPM,"03:30"`, `USB TIMEAM,"09:15"`, `USB TIME,"15:30"`), SOFTWARE ID NOT FOUND, 80 COLUMN CARD NOT FOUND, NO OR INCORRECT PRINTER CARD FOUND, NO SUCH LINE NUMBER FOUND (LIGHTRM, HIDERM), UNACCEPTABLE CHARACTER IN HEXADECIMAL NUMBER (`USB SHAPE (65,"0000111100001111")`: 16 hexadecimal digits are refused, the example needs checking). The DOS commands on the Superboard print the DOS V1.4 banner then FILE NOT FOUND IN DIRECTORY (LOCK, UNLOCK, IMGTODISK).
- Ten Superboard results depend on files or NVRAM left by earlier cases (the USB directory and NVRAM of the private Emma copy are not restored between cases): C1549, C1552, C1556, C1561, C1562, C1613, C1614, C1619, C1646, C1648; their `evidence_to_set` says "state dependent". the runner does not restore them yet (to do before a re-run).
- Core: `PRINT RND` .59848 and `RND(6)` 4 right after start (repeatability not tested); `EOD` $441A and `EOP` $4411 with no program; `RENUMBER` with no program prints `0 COMP BR`; `EDIT 10` without line 10 leaves " EDIT 10" on the edit line; `DATA` in direct mode: no error; `LET B=#F8: C=@1F3` gives ERR CODE 27 (the `#`/`@` notation as written is not accepted in LET); `IF A$ = "LIST" LET B=3 : GOTO 100` ERR CODE 54; `GOTO 100*(A-B)` ERR CODE 46; `CALL @4400` ERR CODE 5; `USR(@4400)` leaves no READY.
- DOS sequences (block B29, box, disk restored per case): SAVE,"TST" lowers FREE BLOCK from 076 to 075; SAVE then NEW then LOAD,"TST" then LIST and RUN work (`10 PRINT "HI"`, HI); REN keeps 075; DEL restores 076; LOAD after DEL gives ERR CODE 130; SAVE of machine code (@4400,@4500) gives 075; `DOS OPEN,*1,"NOFILE"` ERR CODE 130; `DOS CLOSE,*1` without OPEN ERR CODE 133; `DOS CAT /2` lists the second disk (F&M-H SW, 13 files); the catalogue shows only 16 lines, so a 17th file (TST) is not visible on the screen. The DOS banner appears after the first DOS command of a run.
- Data-file scenarios C1759, C1761, C1762 failed with ERR CODE 3 AT LINE 10 because my program used `DIM A$(5)`: string arrays take no DIM (as your data say). I corrected the three programs (numeric arrays only in DIM) and the cases must be re-run.
- The 37 examples of the F&M layer in block B28-ex-fm ran on ROM F&M V3.10 (no V2.00 ROM): not valid for V2.00, I did not fill them. Block B31-fm-load (loads `F&M Basic.comx` into Emma with `-s`) is ready and has not been run yet.

## Files (md5)

data/sources/comx35/coverage_examples.csv fec1e6e0554711f889a142fc14c56e92; data/sources/comx35/coverage_rulet.csv 8708b6206471732fe7fdf048cb744b7d; generators tools/testsuite/gen_comx35_dos_seq_cases.py, tools/testsuite/gen_comx35_fm_load_cases.py

## Decisions to log

None.

## Not verified

- Results are read from screenshots by eye; numbers and messages were checked on the images.
- "Superboard V1.2 BUILD 201" is what `USB VER` printed in this firmware (sb.e000 core, BASIC V1.02): other builds not tested.

## Contradictions

None found against the documents I read.
