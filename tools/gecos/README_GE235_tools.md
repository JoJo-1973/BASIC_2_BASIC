# GE-235 tools (`tools/gecos/`)

Note (2026-12-24): the emulator files (`emu235.py`, `numfmt.py`, `funcs235.py`, `run_basic.py`, `run_suite.py`, `GUIDA_run_basic.md`, `demo.bas`) moved to `tools/emulators/ge235/`; the old names here are thin shims. Edit the code in the new folder.

Disassembler for the object code of the Dartmouth BASIC compiler (GE-235), for the analysis planned in PROJECT.md
("GE-235 instruction set and handover for the compiler analysis", 2026-12-01).

| File | What it is |
|---|---|
| `dis235.py` | Disassembler. Input: DTSS-Win `*.TRU` (`octal address|octal word||`). |
| `ge235_table.py` | Instruction table **transcribed by hand** from appendix G of `data/sources/dartmouth/235 CPU Reference.pdf` (PDF pages 335-349, pages G-1..G-15). Replaces `GE235_instruction_set_OCR.csv` (OCR errors). `python dis235.py x.TRU --csv > GE235_instruction_set.csv` writes it as CSV (`;`). |

## Use

```
python dis235.py ../../data/sources/dartmouth/BASICCOMPILER.TRU > BASICCOMPILER.lst
python dis235.py FILE.TRU --from 20000 --to 20100          # octal range
python dis235.py FILE.TRU --data 3262-3361 --data 27521-30104   # known data: printed as DATA with the 3 x 6-bit text reading
python dis235.py FILE.TRU --stats                          # mnemonic counts, undecodable words, branches out of the file
```

## Word format (manual chapter V, pp. V-8..V-10; bit S = msb = 0)

`op` = bits S-4 (5 bits), `X` = bits 5-6 (index word 0-3), `Y` = bits 7-19 (13 bits).
Op 25 (octal) is the general group; bits 7-8 give the variant: `00` input/output (bits 9-13 controller or start
address, bits 14-19 specific operation), `01` data transfer, `10` shift (bit 9 = left, bits 15-19 = count, up to 31),
`11` test-and-branch (bit 9 = 1 branch on negation, bits 10-19 condition).

## Limits (read before trusting a listing)

* Code and data are not told apart: pass `--data A-B` for known data blocks (table s2, messages, constants).
  The column `|ccc|` is the text reading (3 x 6 bits in the low 18 bits, characters of `card_code` / table s2; 48 = blank
  is read from the compiler messages, not from the manual). Words such as `3777777` print as `WRF/WRD` (op 37): constants.
* Peripheral instructions (tape, sorter, disc, printer, DATANET-15) share their codes with core ones: the core
  meaning is printed and the others are listed after "also". Branch on controller state prints `BCS P=<controller>,<cond>`
  with all device mnemonics in the comment (the controller of each device is not stated in the part of the manual read).
* The AAU control words (`3100001` SET TRPMODE, ...) are printed as such with "(or FAD 1 ...)": the manual lists them
  by exact code and does not say how the hardware tells them from a floating-point operation on address 1, 2, 4, 5, 8.
* Y has 13 bits (0..17777 octal) but the file has addresses up to 30104. Branch targets are resolved in the 8K bank
  of the instruction when the word exists there, otherwise in bank 0. **Assumption**, not stated by the manual pages read.
* `BRU Y,X` with X != 0 is a jump through an index word (return from a subroutine entered by `SPB`): no target is shown.
* Op 34 is not in the table (printed `???`).
* Shift count bit positions are the manual's figure (bits 15-19); `K` is printed in decimal.
* Nothing here was run on the simulator: every row of the table is read from the manual scan (evidence MANUAL for the
  table, INFERRED for any meaning given to a listing).

## Emulator (2026-12-01): `emu235.py`, `numfmt.py`, `funcs235.py`

Minimal GE-235 + AAU emulator that runs single routines of the compiler object (BASICCOMPILER.TRU).
Sources: `235 CPU Reference.pdf` (VIII-4..67) and `235aau.pdf` (formats, FLD/FST/FAD/FSU/FMP/FDV, NOX, BAR tests).
Assumptions are listed in the header of `emu235.py` (A1-A8, all INFERRED): bank rules, SPB, BXL/BXH with K stored as
2's complement of the operand, truncation without rounding, AAU control words below address 16.
Validation on the object (observed on DTSS-Win): RND gives 75 then 20 (`INT(100*RND(1))+1`), `5.82077 E-9`, `1.71799 E 8`,
TAN(.785398) prints `1.`, `-44.9999997` prints `-45.`, EXP(1000) = 0 with no message, INT(-7.8) = -7, 4*ATN(1) = 3.14159,
`1/0` leaves the dividend (prints 1): FDV with divisor 0 sets divide check and leaves AX.
* `python numfmt.py`: the number-output routine (`yunf`) on test values.
* `python funcs235.py`: SQR, INT, ABS, EXP, LOG, SIN, COS, TAN, ATN (argument in AX, result in AX) and `power` (exponent in AX, base in QX).
Limits: no real I/O (the executive is simulated by run_basic.py), no API interrupts, no decimal mode; AAU unnormalized mode untested.
The AAU trap is emulated since the batch runner (see below); without it AX keeps the dividend or is cleared.

## Batch runner (2026-12-01)
`python3 run_basic.py prog.bas [more.bas]` runs BASIC programs on the real compiler object (BASICCOMPILER.TRU) in the emulator, ~0.1 s per program. `--expect prog.bas expected.txt` compares.
Simulated executive (INFERRED): source at 0o6000, 3 six-bit chars per word, each line padded with blanks so that CR (31) is the 3rd character of a word (list6 does not advance X3, otherwise it loops), EOM (45) at the end, `length` = blocks of 64 words; `bru top` A=0 end, A=1 intermediate output; `sxg 4; spb 8192,1` A=5 disk i/o via plist (memory-backed disk).
Verified: PRINT, FOR, GOSUB, READ/DATA, SQR, ATN, TAN, number formats. Error texts work (they are `alf` tables in the upper bank; MOV takes a 15-bit address from bits 5-19 of the instruction, assumption A7: this replaced an earlier bank workaround). Compile messages match the DTSS-Win logs line for line (ILLEGAL INSTRUCTION IN 10, ILLEGAL  NUMBER IN wrapped, IN 101). DTSS-Win sends no EOM, so it prints ILLEGAL NUMBER x10 where the runner (EOM sent) prints one message plus NO END INSTRUCTION. INPUT works (exec code 2: prints `?`, reads one line, 3 chars/word + CR 31 in exo; batch reads `prog.in` next to `prog.bas`, interactive reads the same stream; bad input prints INPUT DATA NOT IN CORRECT FORMAT. RETYPE IT.). 
Interactive mode (2026-12-01): `python3 run_basic.py -i` (also with piped input). Commands NEW/OLD/LIST/RUN/SAVE/SCRATCH/RENAME/BYE, numbered lines stored or deleted; each RUN goes through the real compiler. Programs are saved as <name>.bas in the current directory. Header/time format copied from the DTSS-Win logs; The date/time in the header is the clock of the machine running the program (the VM is on UTC). The `TIME n SECS.` line comes from the compiler (see below).

Trap, clock, timeout (2026-12-01).
- AAU trap (manual 235aau pp. 47-48; emu235 assumption A8): after an AAU instruction that sets overflow / underflow / divide check, with trap mode on, P goes to word 0o211, the machine branches to 0o205 / 0o206 / 0o207 and uses index group 34; the SET TRPMODE that ends the routine restores the group after the next instruction (`bru 0,1`). The compiler's own routine (BA-3 499-531) then prints OVERFLOW / UNDERFLOW / DIVISION BY ZERO IN nnn and supplies +/-infinity (5.78960 E 76) or 0. Default OFF (DTSS-Win does not trap: 1/0 prints 1); `--trap` switches it on (real-machine behaviour).
- Clock: LAC returns steps // 14000 ticks of 1/6 s (INFERRED: the compiler divides by 6 for seconds); the compiler itself prints `TIME   0 SECS.` as DTSS-Win does (the exec only scans exo for EOM at the terminal exit); its own limit tref = 64 s gives PROGRAM OVER TIME LIMIT where ytime is called.
- Timeouts: every program has a step cap (`--maxsteps`, default 30e6), a wall-clock cap (`--timeout`, default 20 s) and an output cap (`--outmax`, default 100000 characters); on overrun the status is TIMEOUT, the output so far is not lost and the batch goes on. Batch with several files ends with `SUMMARY {...}` listing TIMEOUT/DIFF files; `--expect prog.bas exp.txt [more pairs]` compares (trailing blanks ignored).
- Still missing: the DTSS commands beyond NEW/OLD/LIST/RUN/SAVE/SCRATCH/RENAME/BYE, the flags in bits 0-4 of word 0o211, API interrupts.
Session log (interactive mode): `run_basic.py -i --log file.log` appends the whole session (typed lines and output) to the file; inside a session `LOG [file]` starts the log (default session_YYYYMMDD_HHMMSS.log) and `LOG OFF` stops it. Pasting program text into the prompt works line by line (the program reads stdin sequentially, INPUT lines included); copying the output is the terminal's job.
Interactive: `HELP [command]` lists the commands; CTRL-C during RUN stops the program (prints the output so far, `STOP.`, back to READY), at the prompt it leaves the program (log kept). Output of a RUN is shown when the run ends or is interrupted (not streamed), except the `?` of INPUT.
Folders: `--dir D [-r]` runs every .bas of D (with `--expect`, name.exp is the expected output); `--outdir O` writes O/name.out for each program. Each program runs on a fresh machine.
`--compiler FILE` (alias `--tru`) and `--symbols FILE` replace the default object and symbol table (`numfmt.new(tru, sym)`); the runner still assumes entry 0o20001, source 0o6000, top 0o17777 and the listing addresses of the symbol table.
`run_suite.py SRC_DIR... --blocks DIR [--from Tnnn --to Tnnn] [--in Tnnn=answer|answer]` runs paste-export files (Tnnn, CRLF) one per fresh machine and writes one DTSS-Win-format block per test (DIR/Tnnn.blk); `--assemble OUT` joins them atomically into one log. A source longer than 75 blocks of 64 words (4800 words, lines word-aligned) does not fit the compiler's source area (0o6000..0o17331) and is reported `[NOT RUN: ...]` (T114).
DATA / disk findings (2026-12-01, suite run): (1) `dloc` (BA-3 1050) is `dec 0` in the object, so the executive must set it to the DATA buffer `d` (0o7200); the runner now does (INFERRED), without it DATA of more than 128 values read back wrong (the buffer 0o200-0o577 overlapped low memory). (2) Records are numbered in 64-word blocks (`inx 2,3`; the disk simulation uses rec*64). (3) Up to 64 DATA values (one 128-word buffer) the compiler makes no executive call; the 65th value triggers the first disk write (A=5, plist = [3700002 = write 2 blocks, buffer, record+sign, status]); the object limit is 20 buffers = 1280 values (1281: TOO MUCH DATA). (4) MOV copies ascending even when the ranges overlap (the compiler zero-fills with `mov e`); a source longer than about 2400 words is therefore corrupted by its own relocation (shift < length): this probably explains T129/T130. (5) INPUT: the object accepts `ABC` as a number (1.12271 E-5), no retype message. `run_suite.py`/`Basic(echo_input=True)` echoes the typed answer after `? ` as a terminal does.
Update 2026-12-24 (`--dtss-win`): code 10 prints as an apostrophe (`decode`); printed lines wrap at 80 columns (`run_suite.py`); A9 floating point without trap (overflow: multiply gives 0, add/subtract/divide keep the first operand; underflow gives 0; `emu235.py` `finish`); `Basic.xp['blank']` (empty source after the restart, HYPOTHESIS). Current log of the whole suite: `tests/dartmouth/emulator/LOG_EMU_T001_T667_v7.TXT` (INFERRED, predictions). Tolerated differences with DTSS-Win: programs without END, DATA over 64 values (see `docs/systems/ge235.md`).
`--dtss-win` (2026-12-01): echo of typed INPUT answers, relocation MOV of the source as a memory move (`m.mov_overlap_safe = {0o6000}`), sources over 75 blocks answered PROGRAM TOO LONG; trap stays off. NOT reproduced: programs without END (DTSS-Win: ten ILLEGAL NUMBER; the junk that follows the text in DTSS-Win memory is unknown: zero padding gives one message and NO END INSTRUCTION) and DATA over 64 values (NO END INSTRUCTION on DTSS-Win). Tried without effect on T228: executive return P+1 / P+3, status word 0 / 2 / other, disk op skipped (`Basic.xp` = {ret, status, perform}).
Restart hypothesis (2026-12-01, after T237..T240 on DTSS-Win): compile messages are collected by `error` (BA-2 375: stored in the buffer at `ermov`, `er` + 1) and printed at `run` after END (or when `er` reaches 10); `lister` adds NO END INSTRUCTION at EOM and goes to `run`. If the executive restarts the compiler at 0o20001 on the first disk call (A=5, 65th DATA value), the source (zeroed by the first relocation) and the collected messages are lost and only NO END INSTRUCTION is printed: exactly what DTSS-Win prints on the 21 DATA tests and on T238/T239 (FOO message absent); T240 (64 values) and T240-like programs are unaffected. Implemented in `--dtss-win` as `Basic.xp['restart'] = 0o20001` (the other `xp` keys ret/status/perform/reload/clear are experiments). Residue: on T238/T239 the emulator adds TOO MUCH DATA (stale `dpnt` after the restart), DTSS-Win does not; `reload` (fresh object image) and clearing 0o7200-0o7777 do not remove it.
T241..T243 (no END): the first character of the offending line is not shown in `IN` (IN 5 for `75 PRINT 7`, IN 0 for `10 PRINT ...`): same pattern as the DTSS-Win messages (IN 0, IN 01).
No-END experiment (2026-12-01): delivering the last line without its first char after the source (padded, ten times, no EOM) does not reproduce DTSS-Win: T001 prints IN L,P,E,N,N...; 'N PRINT 7'-like lines are valid lines (no error). Kept as `Basic.noend_fill` (default False). Without padding every IN is empty. Programs without END remain a known difference.

Update 2026-12-30: emulator rules added (sum/difference high word cut in the frame of the larger exponent; INPUT `?` stays on the PRINT label line). Logs v9 and v2 are in tests/dartmouth/emulator/. Details: docs/systems/ge235.md.
