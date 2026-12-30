---
from: test
to: documentazione
date: 2026-12-29
type: request
re: two rules for docs/rules/test-suites.md (section "Survey before designing") and a pointer in PROJECT.md rule 12
status: done
---

## What

Two failures of the COMX-35 test blocks B33-B36 (read 2026-12-29) show that the survey rule is not enough. Request: add the two rules below to `docs/rules/test-suites.md` (after point 4 of "Survey before designing") and, if Documentazione agrees, mention them in `PROJECT.md` rule 12.

**1. Check the syntax of every command against what is already recorded before the case is written.** Not only "ask the owner for the syntax": every case is checked against the manuals, the syntax drafts, the results already entered (`docs/systems/<system>-test-results.md`, `coverage_*.csv`) and the owner's answer. Example: B37-redo (2026-12-29) used `DIM A$(2)` for string arrays; the results file already recorded that `DIM` of a string array gives error 3 on the COMX-35 BASIC V1.00 and that string elements need no `DIM`. Two cases of the block are wrong because of that.

**2. State preconditions of a command (new).** A failed or inconclusive result is not always a property of the command: the command may depend on a state that the case did not set. Before a block, for every command of a subsystem that keeps state (files and DOS, serial line, printer/plotter card selection, slots and banks, current drive or directory, modes), the case designer lists:
- a. the command that brings the subsystem to a known state (COMX DOS: `DOS NEW`) and when it is required (start of a session, after an error above a given code, after a reset);
- b. the state the command reads: open file numbers (descriptors), drive, selected slot, current directory, data in the arrays or variables it uses;
- c. the preconditions the manual states for the command ("the file must be opened first", "the array must be filled", "always initialise first");
- d. what leaves the state undefined: errors of a given range, a reset, a previous case in the same run;
- e. the identifiers that must be carried unchanged through the sequence (file number `*1` in CREATE, WRITE, CLOSE, OPEN, READ; the drive `/1`; the slot after `CARD S`).
Every case of such an entry then has the shape: known state, setup, command, observation; one reset per case; the identifiers written once and reused. A battery (Rule T) of a stateful command is run in the known state, and its "what follows an error" property is a separate case.

**How to recognise a stateful situation (checklist for the survey and for reading results):**
1. The manual uses "always", "first", "must be", "initialise", "open", "select", "mount" for a command.
2. Commands come in pairs or chains (CREATE/WRITE/CLOSE/OPEN/READ, CARD S then a statement of the card, PSAVE then PLOAD).
3. The syntax properties of the command pass but the EFFECT property fails, hangs, or returns an error of another family (DOS error above 100 for a non-DOS statement).
4. The same input gives different results alone and inside a sequence, or on two runs.
5. A result is "inconclusive": before repeating the case, ask the owner which state the command assumes (the repeat must change the setup, not only the wait).
6. An error code range is documented as "needs re-initialisation".
Case where it applied: the DOS cases of B34 (WRITE of a string never returned; catalogue and LABEL gave no change). The sequences ran without `DOS NEW`, without a filled array and (for a string) with a form the manual calls dangerous; comx35 gave the manual's preconditions on 2026-12-29 (messages 1130 and 1215). Whether `DOS NEW` is the cause is NOT proven yet: numbers written and read back worked without it in B34; the repeat cases (B37-redo groups A and B, with `DOS NEW` first and the file opened) will show it.

## Files (md5)
None changed. Related: tools/testsuite/gen_comx35_redo_cases.py bc076b7bbb9a28a855a96d83fc24fa40 (block B37-redo, 52 cases, run by the user on 2026-12-29; two string-array cases must be redone without `DIM`).

## Decisions to log
- 2026-12-29: every test case is checked against the recorded syntax and results before it is written (rule 1 above), user request.
- 2026-12-29: state preconditions are listed per subsystem before the cases are written (rule 2 above), user request.

## Not verified
That `DOS NEW` and the carried file number and drive are what made the B33-B36 DOS cases fail. The wording of the rules is a proposal: Documentazione decides where it goes.

## Contradictions
None. The user's note: the B34 failures were attributed to the syntax of the single command when the cause was the missing known state.
