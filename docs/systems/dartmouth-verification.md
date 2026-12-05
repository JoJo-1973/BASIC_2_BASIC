---
owner: chat "Documentazione" (provisional; owner chat to be confirmed at migration)
scope: Dartmouth: compiler reply, test chat T001-T267, verified = 1; text moved verbatim from PROJECT.md, not yet consolidated
status: draft
last_review: 2026-12-06
cap: 15 KB
generated_by: docs_split.py
---

# Dartmouth: compiler reply, test chat T001-T267, verified = 1

<!-- moved verbatim from PROJECT.md (md5 21888ad83e026787ff5d21613940f87a), paragraph ids 97,98,99,100,101,102,103,104; phase 3 consolidates -->

### Dartmouth chat: reply from Tassonomia on the compiler (2026-12-01)

- Tassonomia added the lineage node "Telebasic rev. 1" (code DARTMOUTH_TELEBASIC_REV_1, VERSION, 1965, between the 2nd and 3rd edition, reservation 21) with a SAME_HARDWARE relation to CARD_BASIC. DTSS-Win and the D-30 Executive stay out of the tree and relations (simulator/firmware, not dialects). TEACH is a note only. lineage.py was rerun by them; the database was not rebuilt.
- dartmouth.py: the note of source [7] now carries the cross-reference (name, code, placement, reservation). No dialect was created for the compiler, so nothing to send for dialect_name. Needs `python rebuild_all.py`.
- Pending for Tassonomia: confirm or correct the placement after the tests; date/cause of the "Changed for TEACH" change if found.

### Dartmouth chat: results of the test chat T001-T267 registered (2026-12-01)

- Source: report of "Test e verifica esempi" (83 PASS, 2 FAIL = T004 and T027, 8 NOT TESTABLE = T040-T047, 174 OBSERVED); all INFERRED/OBSERVED, `verified` untouched (0).
- dartmouth.py (ERRORS note of the 2nd edition, PRINT note, PROGRAM_TOO_LONG, TOO_MUCH_DATA): new paragraph "Final tests of 2026-12-01" and corrections of my inferences:
  * PROGRAM TOO LONG: 240 lines with one constant (table f reading holds, the "81 lines / 150 constants" reading is dropped), 75 lines with different constants.
  * DATA: only 64 values run, 65+ give NO END INSTRUCTION: the 5120 inferred from the object is NOT confirmed, cause unknown (open).
  * GOSUB: the counter test prints 1..162 then the error = 161 nested GOSUB succeeded, the 162nd failed: the inferred 161 stands (the test chat read it as "162").
  * Constants of 10+ digits and 1.2.3 typed in a program loop on OVERFLOW IN 0; values below 0.1 print in E form; LOG(0)/0^-1 give -/+5.78960 E 76 (not infinity); EXP and RND values updated; TOO MANY LABELS ~175; DIM 2000 ok, 2500 too large.
- Open: T004 (END #1 without line numbers gives ILLEGAL NUMBER) and T027 ((-2)^3 prints -8 vs manual 8): user decides whether to change the expected value or keep the documented difference. Needs `python rebuild_all.py`.
- Tassonomia: placement of Telebasic rev. 1 is not contradicted (240-line limit matches the table-f reading); nothing to correct yet.

### Dartmouth chat: verified = 1 set on the user's instruction (2026-12-01, evening)

- The user asked to set everything to verified. Applied to what passed on DTSS-Win (compiler of Feb 1965): 32 examples (plus identical copies in other editions) and 43 error rows of ENTRY_ERRORS_1/3 (CHECKLIST.md: 83 PASS = 32 examples + 51 cases, 8 of them measure series DIM/PRINT labels that are observations, not data rows).
- NOT marked: the 2 FAIL (T004 END #1, T027 power of a negative number: expected stays the manual's, difference in the note, by the user's choice), the 8 NOT TESTABLE (3rd edition features) and every OBSERVED case.
- Implementation: block `_apply_verified_20261201()` at the end of data/dartmouth.py (before `if __name__`), with the ids listed in `_VERIFIED_EXAMPLES_20261201` / `_VERIFIED_ERRORS_20261201`; the data lines themselves still say verified=False. Counts after import: 77 examples and 47 error rows verified in total.
- Consequence for the test suite: verified examples are left out of the export, so every Tnnn name shifts: the test chat must regenerate export and checklist before the next run. Needs `python rebuild_all.py`.

- Test chat reply (2026-12-01, evening): export and checklist regenerated with the current dartmouth.py (236 programs T001..T236; 52 PASS, 2 FAIL = T001 END #1 and T008 power, 8 NOT TESTABLE = T010-T012, T014-T018, 174 OBSERVED). GOSUB confirmed at 161 levels (their earlier "162" was a misreading, corrected in their case M9 and tests/PROCEDURE.md). The 43 verified error rows stay exported (they are cases of tests.json). Open: DATA limit (64 on DTSS-Win vs 5120 inferred from the object). Rule: warn the test chat before adding or removing examples in the middle of dartmouth.py (names shift).
- GE-235 suite run (2026-12-01, repeated after the reply of the chat "Test e verifica esempi": 202/236 equal to DTSS-Win in the first run): `tools/gecos/run_suite.py` ran the 236 Dartmouth paste tests on the emulator without --trap; log `tests/dartmouth/emulator/LOG_EMU_T001_T236.TXT` (overwritten; DTSS-Win log format; the comparison is done by that chat, `tests/dartmouth/EMULATOR_COMPARE.md`). Second run: `dloc` set to the DATA buffer (emulated executive fix), INPUT answers echoed (`? 2,5`), T009=2,5, T092=ABC then 5 (the object accepts ABC as 1.12271 E-5, no retype message), 8 TIMEOUT (T097 T129 T130 T140 T141 T150 T187 T188), 1 NOT RUN (T114: source of 4992 words exceeds the 4800 of the source area). DATA > 64 values: the compiler has no limit there (object limit 1280 values, 1281 gives TOO MUCH DATA); the 65th value triggers the first executive disk call, so the NO END INSTRUCTION of DTSS-Win comes from its handling of that call (hypothesis). Details in README_GE235_tools.md ("DATA / disk findings").
- GE-235 `--dtss-win` option (2026-12-01): echo of INPUT answers, source relocation as memory move, PROGRAM TOO LONG above 4800 source words; suite re-run with it (log overwritten, 6 TIMEOUT: T097 T140 T141 T150 T187 T188; T114 now PROGRAM TOO LONG; T129/T130 now compile errors, no loop). Still different from DTSS-Win: programs without END (T001, T052) and DATA over 64 values (21 tests); both documented in GUIDA_run_basic.md.
- GE-235 probes T237..T240 (2026-12-01): run with --dtss-win into tests/dartmouth/emulator/LOG_EMU_T237_T240.TXT (T237 loops on OVERFLOW IN 0 because 1234567890 is a 10-digit constant, so it is not a clean 'no END' probe; T238-T240 give ILLEGAL INSTRUCTION IN 10/80/80 with no NO END INSTRUCTION). Waiting for the DTSS-Win logs of the chat "Test e verifica esempi".
- GE-235 restart hypothesis for DATA over 64 values (2026-12-01): with `--dtss-win` the first disk call (A=5) restarts the compiler at 0o20001; this gives on the emulator exactly NO END INSTRUCTION alone for the 21 DATA tests, T238, T239 (residue: extra TOO MUCH DATA on T238/T239) and leaves T240 unchanged, as DTSS-Win. HYPOTHESIS, not proved. The 236-block log was NOT regenerated with it yet (waiting for the go-ahead of the chat "Test e verifica esempi"). T241..T243 run into tests/dartmouth/emulator/LOG_EMU_T241_T243.TXT.
- GE-235 suite on the emulator (2026-12-01): tests/dartmouth/emulator/LOG_EMU_T001_T243.TXT (md5 fd08b4e0, 243 blocks, `--dtss-win`, --in T009=2,5 --in T092=ABC); 227/243 identical to DTSS-Win (see tests/dartmouth/EMULATOR_COMPARE.md). Open known differences: programs without END (T001, T052, T241..T243: DTSS-Win ten ILLEGAL NUMBER, emulator one + NO END INSTRUCTION; the rule 'last line without first char' does not reproduce on the object, `noend_fill` in run_basic.py is an experiment kept OFF), extra TOO MUCH DATA on T238/T239, T129/T130 not comparable. Restart hypothesis for DATA>64 closes 21 tests + T039 (not proved). Re-run the suite into a NEW file if --dtss-win changes.

- Test chat news (2026-12-01, night, tests/dartmouth/EMULATOR_COMPARE.md; new cases T237..T243 appended): INPUT with letters (ABC) is accepted on DTSS-Win and prints 1.12271 E-5, so INPUT DATA NOT IN CORRECT FORMAT is not confirmed for that kind of answer; DATA: the object accepts 1280 values (20 buffers of 64, TOO MUCH DATA at 1281), the 64 limit coincides with the first disk call of the executive, and from 65 values DTSS-Win prints only NO END INSTRUCTION (INFERRED, from the disassembler chat); no-END programs give ten ILLEGAL NUMBER with the line number of the text without its first character. Registered in the ERRORS note of dartmouth.py (md5 changed), needs `python rebuild_all.py`; verified untouched.
