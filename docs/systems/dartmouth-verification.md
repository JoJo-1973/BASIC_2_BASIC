---
owner: chat "Dartmouth" with chat "Test e verifica esempi" (consolidated by "Documentazione" 2026-12-06)
scope: Dartmouth examples and tests on DTSS-Win: examples from DTSS-Win, suite T001-T290 status, verified flags, open differences, Tassonomia placement of Telebasic rev. 1
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Dartmouth: verification and test status

Suite procedure: `tests/PROCEDURE.md` (chat "Test e verifica esempi"); results `tests/dartmouth/CHECKLIST.md`, `EMULATOR_COMPARE.md`. The emulator side is in `ge235.md`; limits are in `dartmouth-limits-and-errors.md`. Dated entries are in `docs/DECISIONS.md` (D-0015..D-0026).

## Examples taken from DTSS-Win

- The 18 BAS* programs and the BASIC programs of its LIB (not AVELOG, already entered from the May manual, nor FTBALL, 5.7 KB) are examples with source [8] and the file name as page, `^` written as an up arrow. Placement: with `;`, subscript 0 or STOP in the 2nd edition entries, with INPUT in the 3rd, the others in the core.
- The outputs run by the editor (all BAS*, BASLIS, the LIB programs, GUESS with one short game) are in `DTSSWIN_OUTPUT` as verified expected results, error messages included; MORT keeps only its first and last lines. `DTSSWIN_NOTE` adds remarks on single runs (NORMAL loses its last step to rounding, QUAD shows SQR of a negative number going on). AVELOG marks the manual example of LOG as verified.
- Examples of the relational operators: one each for `<=`, `>`, `>=`, `<>` and, in Card BASIC, LQU, GRT, GQU, NQU; written from the rule, `verified` 0, not run (`dartmouth-card-basic.md`).

## Behaviour of the compiler of February 1965 on DTSS-Win (TESTED)

- Already like the 3rd edition: `-X^2` = 9 (the 1st-edition manual says `(-X)^2`; notes only, not corrections of the 1964 manuals), `(-2)^3` prints -8 (the manual says 8), INT(-7.8) = -7, `FOR Z = 2 TO -2` leaves Z = 1, A(0) and `FOR X1` accepted, nested GOSUB work, a syntax error stops the run (`ILLEGAL FORMULA IN 20`).
- Run-time messages that do not stop: SQUARE ROOT OF NEGATIVE NUMBER, LOG OF NEGATIVE NUMBER. `OUT OF DATA IN n` stops. `1/0` prints 1 with no message. RND gives the same sequence on every RUN (GUESS: 75, then 20).
- Unreadable INPUT value: `INPUT DATA NOT IN CORRECT FORMAT. RETYPE IT.`, but letters such as `ABC` are accepted and print 1.12271 E-5, so the message is not confirmed for that kind of answer.
- Lower-case statements are rejected at RUN (`ILLEGAL INSTRUCTION`). Round brackets in a label print as square ones (`PRINT "()"` gives `[]`; the cause is table `s2`, see `ge235-compiler-analysis.md`).
- Constants of 10+ digits and `1.2.3` typed in a program loop on `OVERFLOW IN 0`; values below 0.1 print in E form; LOG(0) and 0^-1 give -/+5.78960 E 76 (not infinity); EXP and RND values updated; TOO MANY LABELS about 175; DIM 2000 ok, 2500 too large.
- Program size: 240 lines with one constant, 75 lines with different constants. GOSUB: the counter test prints 1..162 then the error: 161 nested GOSUB succeed, the 162nd fails (the test chat first read "162"; corrected in its case M9 and `tests/PROCEDURE.md`). DATA: only 64 values run, 65+ give NO END INSTRUCTION alone (cause: `ge235.md`).
- Programs without END give ten ILLEGAL NUMBER with the line number of the text without its first character. No tokens (the program is kept as text), no abbreviations. Variables and program in memory are TO_DO; musical notes NOT_APPLICABLE.

## Suite status

- First run (2026-11-30): 52 PASS, 31 FAIL, 18 OBSERVED. The FAILs were mostly 3rd-edition examples that the compiler of February 1965 cannot run, plus known format differences.
- Test chat report T001-T267 (2026-12-01): 83 PASS, 2 FAIL (T004 END #1 without line numbers gives ILLEGAL NUMBER; T027 `(-2)^3` prints -8 vs the manual's 8), 8 NOT TESTABLE (T040-T047, 3rd-edition features), 174 OBSERVED. All INFERRED/OBSERVED.
- Links INCORRECT FORMAT for GO TO, GOSUB, NEXT, INPUT, ILLEGAL VARIABLE for DIM and TOO MUCH DATA come from the compiler listing (item 3 of `ge235-compiler-analysis.md`) and are not confirmed by the programs of the suite (other forms may trigger them).
- After verified = 1 (see below) the export was regenerated: 236 programs T001..T236; 52 PASS, 2 FAIL (T001 END #1, T008 power), 8 NOT TESTABLE (T010-T012, T014-T018), 174 OBSERVED; then new cases T237..T243 appended (243 in all). The verified error rows stay exported (cases of `tests.json`).
- DIM limit bisected on DTSS-Win (2026-12-06, cases T244..T290 appended at the end of `tests.json`; suite now 290 rows: 52 PASS, 228 OBSERVED, 8 NOT TESTABLE, 2 FAIL): see `dartmouth-limits-and-errors.md`.
- Rule: warn the test chat before adding or removing examples in the middle of `data/dartmouth.py` (names Tnnn shift, because verified examples are left out of the export).
- The 2 FAIL are kept: expected stays the manual's, the difference is in the note, by the user's choice.

## verified = 1 (user instruction, 2026-12-01)

Applied to what passed on DTSS-Win (compiler of Feb 1965): 32 examples (plus identical copies in other editions) and 43 error rows of ENTRY_ERRORS_1/3 (83 PASS = 32 examples + 51 cases, 8 of them measure series DIM/PRINT labels that are observations). Not marked: the 2 FAIL, the 8 NOT TESTABLE, every OBSERVED case. Implemented by `_apply_verified_20261201()` at the end of `data/dartmouth.py` (ids in `_VERIFIED_EXAMPLES_20261201` / `_VERIFIED_ERRORS_20261201`; the data lines still say verified=False). After import: 77 examples and 47 error rows verified in total (database of 2026-12-06: 99 verified examples across all Dartmouth layers, 72 not).

## Taxonomy

Tassonomia added the lineage node "Telebasic rev. 1" (code DARTMOUTH_TELEBASIC_REV_1, VERSION, 1965, between the 2nd and 3rd edition, reservation 21) with a SAME_HARDWARE relation to CARD_BASIC. DTSS-Win and the D-30 Executive stay out of the tree and relations (simulator/firmware, not dialects). TEACH is a note only. The note of source [7] in `dartmouth.py` carries the cross-reference; no dialect was created for the compiler. The placement is not contradicted (240-line limit matches the table-f reading). Pending for Tassonomia: date/cause of the "Changed for TEACH" change if found.

## DTSS-Win edge cases for the GE-235 emulator

The model of DTSS.EXE (executive, line handling, limits, run time, the unexplained cases: no END, DATA over 64 values, characters 83-84) is in `dtss-model.md`.

## Open

- T004 / T027: decided on 2026-12-06 (D-0083): the expected value stays the manual's and the DTSS-Win difference stays in the notes. Closed.
- DATA over 64 values and programs without END: see `dtss-model.md` and `ge235.md`.
