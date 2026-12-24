# GE-235 emulator (run_basic.py) against DTSS-Win: suite of 236 tests

Run of 1/12/2026 by the chat "Disassemblatore GE-235": `LOG_EMU_T001_T236.TXT` (md5 9f2227a6729a0fccd7f7367f4f802411; deleted on 2026-12-01 at the user's request, superseded by `tests/dartmouth/emulator/LOG_EMU_T001_T243.TXT`, the fourth run;
run_basic.py 6b52f28a..., emu235.py 86bebc2a..., --timeout 20, --maxsteps 30000000, --outmax 100000, no --trap).
Names Tnnn: those of the export of the evening of 1/12/2026 (`paste/INDEX.md`). Results are INFERRED: DTSS-Win is the reference
(`CHECKLIST.md`), the emulator is the one under test. Differences are the business of the emulator chat; examples are not changed here.

## Summary
- 236 blocks read, 235 run (T114 NOT RUN), 8 TIMEOUT (T097 T129 T130 T140 T141 T150 T187 T188), T139 with two RUN.
- Same output as DTSS-Win: 202 tests; different: 34. Against the expectations: FAIL 4 (T001 and T008 already known; T039 and T052 new),
  PASS 50 (DTSS-Win: 52), NOT TESTABLE 8 and OBSERVED 174 as on DTSS-Win.

## The 34 differences, in groups
1. **Programs without END (T001, T052; also T052 is a FAIL)**: the runner sends the end-of-text mark, so the emulator prints one
   `ILLEGAL NUMBER IN` / `0` followed by `NO END INSTRUCTION`; DTSS-Win prints ten garbled ILLEGAL NUMBER. Known (GUIDA_run_basic.md).
2. **DATA with more than 64 values (21 tests: T039, T180..T182, T201, T202, T204..T206, T217..T223, T228..T232)**: DTSS-Win prints
   NO END INSTRUCTION from 65 values (distinct or repeated; T039 has 210 numbers), the emulator accepts the program and runs it
   (prints 0, 1 or 8, or nothing). Up to 64 values both agree. The compiler on the emulator has no such limit, so the cause is in the
   executive of DTSS-Win (hypothesis, not proved); PROGRAM TOO LONG (T196, T214, T215, T216) does agree.
3. **Large constants and DATA 5000/5200**: T097, T140, T141, T150, T187, T188 loop on `OVERFLOW IN 0` on both (equivalent: 96/192
   repetitions on DTSS-Win before it was stopped, 4608 and `[TIMEOUT]` on the emulator). T129 (DATA 5000): DTSS-Win ILLEGAL NUMBER
   and corrupted memory, the emulator loops on OVERFLOW; T130 (DATA 5200): DTSS-Win prints nothing, the emulator loops on OVERFLOW.
4. **T114 (1000 PRINT lines)**: NOT RUN by the emulator (source does not fit its simulated executive: 4992 words against 4800);
   DTSS-Win prints PROGRAM TOO LONG.
5. **INPUT (T009, T092)**: not comparable. DTSS-Win echoes the typed answer (`? 2,5` then 7); the emulator reads the answer from
   the .in file and does not echo it (`? 7`). The answers differ too (T009: 2,5 against 3,4; T092 "bad then good" was typed by hand
   as ABC then 5, the emulator got 7 only, so the retype message was not exercised).

## Second run (1/12/2026, 20:28): log overwritten, md5 9b579a9dec140ce9515cb081c6ade3c0
run_basic.py 280c0dce..., emu235.py b71b199f...; all 236 tests run again (235 run, 8 TIMEOUT: same ones, T114 NOT RUN). 203 tests identical to
DTSS-Win (one more than before), 33 different; against the expectations FAIL 4 (T001, T008, T039, T052), PASS 50.
- Group 2 (DATA beyond 64 values) is unchanged: 21 tests still differ (DTSS-Win NO END INSTRUCTION, the emulator runs them; T180..T182 now print 0).
  Findings of the emulator chat: the object accepts up to 1280 values (20 buffers of 64 values; 1281 gives TOO MUCH DATA; INFERRED); the 65th value
  fills the first 128-word buffer and causes the first call to the executive for the disk (A=5), so the threshold of 64 coincides with the first
  disk write; before that the compiler never calls the executive. The emulator executive had a real fault (constant `dloc` = 0, to be set to
  0o7200 by the executive), now fixed. What DTSS-Win does with that call is unknown: OPEN.
- Group 3: T129/T130 loop on OVERFLOW in the emulator because a source above about 2400 words is damaged by its own relocation (overlapping MOV):
  an artefact of the simulated executive; plausible cause of the "corrupted memory" of DTSS-Win on T129 (not proved).
- T114 stays NOT RUN (4992 words against 4800, area 0o6000..0o17331); no PROGRAM TOO LONG printed by the emulator.
- INPUT: the typed answer is now echoed after `? ` (`? 2,5`); T009 re-run with 2,5. T092 with ABC: the emulator prints `? ABC` / `1.12271 E-5`
  with no error and does not read the second answer. The DTSS-Win log of T092 holds only `? 15` / `15` (the answer ABC was NOT typed there):
  to compare, T092 must be typed on DTSS-Win with ABC and then 5 (user).

## T092 on DTSS-Win (1/12/2026, 22:08)
The user typed T092 (`10 INPUT X`, `20 PRINT X`, `30 END`) with the answer ABC: DTSS-Win accepts it as a number and prints `1.12271 E-5`, no
retype message, no error; a second RUN with 5 prints 5. This is exactly what the emulator prints (`? ABC` / `1.12271 E-5`): T092 now agrees,
and the codes of the letters sent by the emulator executive are the same as DTSS-Win's. The hypothesis of the case (message
`INPUT DATA NOT IN CORRECT FORMAT. RETYPE IT.` for a letter answer) is not confirmed: a different bad answer is needed to provoke it.
`CHECKLIST.md` has the DTSS-Win result of T092 from this run (replaces the earlier `? 15`, an answer typed without ABC).

## Third run (1/12/2026, 22:19): `--dtss-win`, log md5 d8e28cf557644633ba4d67713fbb3dc3
run_basic.py 1af24e8b..., emu235.py d8bfe441... Option `--dtss-win` (GUIDA_run_basic.md): AAU trap off, echo of the typed answer, source relocation as a
memory move (sources between about 2400 and 4800 words no longer damaged), a source above 4800 words gives PROGRAM TOO LONG (hypothesis of the
executive, based only on T114). 236 blocks, 236 run, 6 TIMEOUT (T097 T140 T141 T150 T187 T188).
- 205 of 236 tests identical to DTSS-Win (203 before); 31 different: 2 without END (T001, T052), 21 DATA beyond 64 values, 6 loops on
  OVERFLOW IN 0 (equivalent behaviour, different repetition counts) and T129/T130. FAIL against the expectations 4 (T001, T008, T039, T052), PASS 50.
- T114: PROGRAM TOO LONG, as DTSS-Win (given by the executive, not by the compiler).
- T129/T130 (DATA 5000/5200): no longer an OVERFLOW loop; the emulator prints compile errors (ILLEGAL CONSTANT, ILLEGAL NUMBER, ILLEGAL INSTRUCTION,
  TOO MUCH DATA); DTSS-Win prints garbled ILLEGAL NUMBER with corrupted text (T129) and nothing (T130). Both are garbage, not comparable.
- Open 1 (no END): the emulator chat suggests the garbage line is a copy of the text shifted by one character (`10 PRINT 5`: IN 0; `10 print 1+12`:
  IN 01). Probe for DTSS-Win: T237 (`10 PRINT 1234567890` without END): the raw log shows which characters follow IN.
- Open 2 (DATA beyond 64 values): threshold = first call of the compiler to the executive for the disk (A=5); object limit 1280 values (1281: TOO MUCH
  DATA, INFERRED). No variant of the emulator executive reproduces NO END INSTRUCTION. Reading of the garbled text of T129 on DTSS-Win: the
  executive of DTSS-Win may damage the source at that call (hypothesis). Probes for DTSS-Win: T238 (FOO before 65 values), T239 (FOO after 65
  values), T240 (FOO after 64 values: control): do the messages of the lines after the DATA appear or only NO END INSTRUCTION?

## Probes T237..T240 on DTSS-Win (1/12/2026, 22:24..22:25)
- T237 (`10 PRINT 1234567890`, no END): `OVERFLOW IN 0` repeated (stopped by hand), NOT the ten ILLEGAL NUMBER: a constant of 10 digits overflows
  before the missing END is found. The probe was badly designed (known overflow); replaced by T241 (`75 PRINT 7`) and T242 (`10 PRINT 123456789`,
  9 digits), both without END, appended: to be typed on DTSS-Win (raw log needed: the characters after IN).
- T238 (FOO at line 10, then 65 values) and T239 (65 values, then FOO): only `NO END INSTRUCTION`; the error of the FOO line is not printed, even
  when it comes BEFORE the DATA. T240 (FOO after 64 values): `ILLEGAL INSTRUCTION IN 80`. So with 65 values the messages of the other lines are not
  printed at all: consistent with the compiler collecting the compile messages (at most 10) and printing them only after END is read, and with the END
  never being read from the 65th value on (hypothesis; it does not say where the text is lost).

Emulator (--dtss-win) on T237..T240 (log `LOG_EMU_T237_T240.TXT`, md5 76a1f33d..., deleted, superseded by the fourth run): T237 TIMEOUT on OVERFLOW IN 0 (as DTSS-Win);
T238/T239/T240: `ILLEGAL INSTRUCTION IN 10` / `IN 80` / `IN 80` with a normal close, no NO END INSTRUCTION: it does not reproduce DTSS-Win at 65 values.
T243 (`10 PRINT "ABCDEFGHIJKLMNOP"`, no END) added on the suggestion of the emulator chat: still to type on DTSS-Win with T241, T242.

## Probes T241..T243 on DTSS-Win (1/12/2026, 22:30): programs without END, raw log
Ten identical `ILLEGAL NUMBER IN` messages each, the number after IN being: T241 (`75 PRINT 7`): 5; T242 (`10 PRINT 123456789`): 0; T243
(`10 PRINT "ABCDEFGHIJKLMNOP"`): 0. Together with T052 (`10 PRINT 5`: 0) and the earlier `10 print 1+12` (01): the number after IN is the line number
of the program text read WITHOUT ITS FIRST CHARACTER (75 -> 5, 10 -> 0), the same line ten times. The letters of the label are not shown (only the
number after IN is printed). The checklist reader shows these results only as `[END MISSING: ILLEGAL NUMBER repeated]` (the digits are dropped); the
raw logs are the source. Confirms the hypothesis of the emulator chat for the first token; what follows the number in the garbage line is not visible.

## Answers of the emulator chat (1/12/2026, 22:34) and a rule for the missing END
- Compile messages are collected (`error`, buffer `ermov`, counter `er`) and printed on entering `run`, after END; with `er` = 10 they are printed at
  once (`err20`); a source that ends without END gets NO END INSTRUCTION from `lister` and then `run` prints the collected messages (emulator chat,
  from the object; INFERRED).
- T241..T243 on the emulator (`LOG_EMU_T241_T243.TXT`, md5 14eaafdd..., deleted, superseded by the fourth run): one ILLEGAL NUMBER (IN 5, IN 0, IN 0) then NO END INSTRUCTION; DTSS-Win:
  ten ILLEGAL NUMBER and no NO END INSTRUCTION. Reading of the raw DTSS-Win logs: T001 (`LET X = (7+8)/3` / `PRINT X` / `END`, no line numbers) gives
  three real messages (IN L, IN P, IN E) and seven garbage ones with an empty number, 10 in all (`er` = 10): the garbage line would be `ND` (last line
  without its first character), with no leading digits; `75 PRINT 7` -> 5, `10 PRINT ...` -> 0. Rule that fits all the data (hypothesis): DTSS-Win
  never delivers the end of text; after the last line it keeps delivering the last line without its first character until 10 messages are collected.
- DATA beyond 64 values (emulator chat, NOT proved): the first call to the executive for the disk (A=5, 65th value) restarts the compiler from
  0o20001; source and collected messages are lost; only NO END INSTRUCTION is left. With it the emulator reproduces the 21 DATA tests and T240; residue:
  on T238 and T239 the emulator also prints TOO MUCH DATA, which DTSS-Win does not.

## Fourth run (1/12/2026, 22:47): `LOG_EMU_T001_T243.TXT`, md5 fd08b4e0..., 243 blocks, 8 TIMEOUT (T129 T130 T140 T141 T150 T187 T188 T237)
run_basic.py 2bb68280, emu235.py d8bfe441, run_suite.py 6c9f101d; `--dtss-win` now includes the restart of the compiler at 0o20001 at the first disk call
(hypothesis for DATA beyond 64 values). This log supersedes the three earlier ones (T001..T236, T237..T240, T241..T243).
- 227 of 243 tests identical to DTSS-Win; 16 different. Against the expectations: FAIL 3 (T001, T008, T052), PASS 51, NOT TESTABLE 8, OBSERVED 181.
- All DATA tests beyond 64 values (21) and T039 now agree. Remaining differences:
  1. Programs without END (T001, T052, T241, T242, T243): the emulator prints one ILLEGAL NUMBER and NO END INSTRUCTION, DTSS-Win ten ILLEGAL NUMBER.
     The rule "the last line without its first character delivered until 10 messages" was tried on the object and does NOT fit (T001 would print
     IN N...; `5 PRINT 7` is a valid line): the mechanism is unknown; the experiment is switched off in the runner (`noend_fill`). Known differences.
  2. T238, T239: the emulator also prints TOO MUCH DATA after NO END INSTRUCTION; DTSS-Win does not (residue of the restart hypothesis).
  3. Loops on OVERFLOW IN 0 (T097, T140, T141, T150, T187, T188, T237): equivalent (same message repeated until stopped).
  4. T129, T130 (DATA 5000/5200): the emulator times out, DTSS-Win prints garbage / nothing: not comparable.

## Sixth run (24/12/2026): `emulator/LOG_EMU_T001_T655_v6.TXT`, md5 3ded0ad0952a38a763747bacbba12e0f, 655 blocks (INFERRED: predictions of the emulator)
Compared with the DTSS-Win observations of `CHECKLIST.md` (T001..T655, editions 1-3 read with the same reader as the checklist; spacing collapsed).
The log has no blocks missing; the five old names T361, T461..T464 (retired programs, replaced by T568..T572) are in the log and in the checklist and are identical.
- **Identical: 624 of 655. Different: 31** (listed below). T573..T655 (series U: columns, unary plus, labels, T639, T649, T652 included) are all identical, including the `'0` pair of T652/T653.
  T639, T649, T652 were typed by hand on DTSS-Win (logs in `tests/dartmouth/logs/`): their text agrees with the emulator.
- Differences, by group:
  1. **Program without END, 15 tests** (T001, T052, T241, T242, T243, T496..T505): the emulator adds one `NO END INSTRUCTION` line that DTSS-Win does not print (ten garbled ILLEGAL NUMBER there). Known; mechanism unknown (see the fourth run).
  2. **Loops that DTSS-Win has to be stopped on, 10 tests** (T097, T140, T141, T150, T187, T188, T237, T508, T510, T544): same message `OVERFLOW IN 0` repeated; the number of repetitions depends on the time (DTSS-Win x96..x768, emulator x1100..x2700 then `[TIMEOUT]`). Equivalent, not comparable.
  3. **Hangs of DTSS-Win, 4 tests** (T451, T453, T455, T457): DTSS-Win prints nothing and hangs, the emulator ends with `[TIMEOUT]`. Equivalent, not comparable.
  4. **Real differences, 2 tests**: T129 (DTSS-Win: ILLEGAL NUMBER lines, garbled; emulator: NO END INSTRUCTION) and T130 (DTSS-Win: nothing printed; emulator: NO END INSTRUCTION). Before v6 the emulator timed out on both.
- Not compared by this reader: the timing lines (`TIME n SECS.`), the heading, the spacing inside lines.

## Seventh run (24/12/2026): `emulator/LOG_EMU_T001_T667_v7.TXT`, md5 0a8db40b2abc21d2dbce17fdcddb1ffa (INFERRED)
Same procedure as the sixth run, against the checklist with T656..T667 added: **identical 636 of 667, different 31** (the same 31 tests as in the sixth run, same groups). T656..T667 are all identical (DIM limit between 2061 and 2099, DATA 65 gives NO END INSTRUCTION alone, wrap at 80, T665 with 78 characters). The five retired names T361, T461..T464 are in the log and identical.
The 31: 15 programs without END (extra `NO END INSTRUCTION`); 10 loops stopped by hand on DTSS-Win and 4 hangs (equivalent, not comparable); T129 and T130 (DTSS-Win garbage or nothing, emulator `NO END INSTRUCTION`; not comparable). The remaining differences are classed tolerated or equivalent by `ge235`.
