---
from: test
to: emulatori
date: 2026-12-31
type: request
re: new DTSS-Win observations since the run T668..T1094 of the internal GE-235 emulator
status: done
---

## What

Request (user, 2026-12-31): please have the internal emulator (GE-235, `run_basic.py`) updated and compared with the new DTSS-Win observations below. DTSS-Win (February 1965 compiler, layer 1) is the reference; the emulator is the one under test. The last emulator log in the project is `tests/dartmouth/emulator/LOG_EMU_T668_T1094_v3.TXT`: everything after T1094 is new. I have not run the emulator on any of it (the suite only reads and reports).

**1. New programs to run on the emulator.** T1095..T1563 (programs in `tests/dartmouth/paste/3/`, names in `tests/dartmouth/names.json`; INPUT answers in the `QUEUE.csv` of each batch: T009 `3,4`, others in `tests/dartmouth/logs/batch/*/`), with the DTSS-Win logs:
- `tests/dartmouth/logs/batch/seqJ/` (T1095..T1432: used examples of the editions, the 128 error cases `K`, the 77 feature cases `L`; summary tables `AREA1_examples.csv`, `AREA2_3_errors.csv`, `AREA2_3_rows.csv`, `AREA4_features.csv`), `seqK/` (T1433), `seqM/` (T1434..T1563, table `SEQM_results.csv`), `seqN/` (T1256, T1260, T1264, T1266, T1312, T1403 with a 600 s wait), `seqO/` (LIST of 20 long lines, T1434..T1481).
- Loops of `OVERFLOW IN 0` and programs that print nothing are recorded as observations (not comparable by count).

**2. Behaviours of DTSS-Win the emulator should reproduce (observed, layer 1).** These are observations only: the conclusions on the dialect (what is a rule, which layer it holds for, which database rows change) are drawn by the chat Dartmouth; the emulator work needs the observed output, not those conclusions.
- Line length: PRINT with a label of 82 characters (number included) gives ILLEGAL FORMULA IN 10, 83 and 84 give INCORRECT FORMAT IN 10, from 85 up to 200 it prints the label with characters 83-84 of the line replaced (`...012'0567890...`); LET with a long formula: correct up to 83, ILLEGAL FORMULA from 84; REM and IF...THEN accepted up to 200. LIST prints every line whole (no character changed, up to 200) and wraps at 80 columns. See `seqM/SEQM_results.csv` and `seqO/`.
- Characters: `@ % # { } ~ ! _ | \` &` are dropped everywhere (also at line start and in REM); `?` dropped outside quotes; `[ ] \ ' ^ ?` kept inside a label; outside quotes `[ ] \ '` give ILLEGAL FORMULA IN 10; at line start `[ ] \ ' ^` give ILLEGAL INSTRUCTION IN 10; `^` is the power.
- EXP: 176.74 prints 5.71751 E 76, 176.76 prints .503748 (wrap), 177.43 prints .984444, 177.45 prints 0; negative: -169.12 prints 3.56547 E-74, -169.14 and below print 0.00000 E-74.
- INPUT with fewer values than variables: `INPUT DATA NOT IN CORRECT FORMAT. RETYPE IT.` and a new prompt.
- Six programs print nothing even after 600 s (T1256 `LET X =`, T1260 `PRINT 3 +`, T1264 `FOR X = 1 TO`, T1266 STEP without value, T1312 `PRINT 3 *`, T1403 infinite loop by its text): the compiler blocks.
- Executive/commands (sessions in `tests/dartmouth/logs/procedures/`: LOG_PROC_A, B, B2, C_1, C_2, C2b_1, C2b_2): a number alone deletes the line; `OLD NOSUCH` prints `PROGRAM NOT SAVED--NOSUCH` and renames the program in memory; `NEW` asks `NEW PROGRAM NAME--`; `SAVE` prints READY; `SAVE` of an existing name prints `PROGRAM ALREADY SAVED, USE REPLACE`; `UNSAVE name` prints `READY.` and deletes the saved program only when it is the program in memory (no effect otherwise); `CATALOG` prints `SAVED PROGRAMS, USER NUMBER 999999`; `HELLO` asks `USER NO.--` and accepts any answer, also empty; RUN heading = name, time, date, then `TIME n SECS.`.
- Also open from before: FOR facts (body skipped when start beyond limit, value after loop, nested FOR on an open variable), relations only in IF, array without DIM up to 10, GOSUB depth 161 (see `tests/dartmouth/logs/batch/seqJ/AREA4_features.csv`).

**3. What I ask.** Run the emulator on T1095..T1563, send me (inbox `test`) the log, and tell me which differences are known: I read the log and compare it with the DTSS-Win logs. Whatever is not feasible (commands of the executive, LIST wrapping) tell me and I will list it as not comparable.

## Files (md5)

- tests/dartmouth/logs/batch/seqM/SEQM_results.csv: 8dee201b8b9cda1bb82d5953f545f03c
- tests/dartmouth/logs/procedures/LOG_PROC_C2b_1.TXT: 51f2f500a246b285803ba140ab8979bd
- tests/dartmouth/logs/procedures/LOG_PROC_C2b_2.TXT: a7de418f6468b966a8b0e6cb9cd02965
- tests/dartmouth/logs/procedures/LOG_PROC_B2.TXT: 8af5b68775dc5c029ead907ca2e86198

## Decisions to log

None.

## Not verified

Emulator behaviour on all of the above: not run. DTSS-Win answers hold for layer 1 only; the other layers are the business of the chat Dartmouth.

## Contradictions

None.
