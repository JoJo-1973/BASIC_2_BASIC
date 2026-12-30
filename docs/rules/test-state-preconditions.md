---
owner: chat "Test e verifica esempi"
scope: state preconditions of the commands of a subsystem that keeps state (files and DOS, serial line, card selection, slots, drives, modes): what to list before the test cases are written and the shape of the cases; wording proposed by Test on 2026-12-29 (D-0496)
status: draft
last_review: 2026-12-29
cap: 15 KB
---

# State preconditions of a command

A failed or inconclusive result is not always a property of the command: the command may depend on a state that the case did not set. Before a block, for every command of a subsystem that keeps state (files and DOS, serial line, printer or plotter card selection, slots and banks, current drive or directory, modes) the case designer lists:

1. The command that brings the subsystem to a known state (COMX DOS: `DOS NEW`) and when it is required (start of a session, after an error above a given code, after a reset).
2. The state the command reads: open file numbers (descriptors), drive, selected slot, current directory, data in the arrays or variables it uses.
3. The preconditions the manual states for the command ("the file must be opened first", "the array must be filled", "always initialise first").
4. What leaves the state undefined: errors of a given range, a reset, a previous case in the same run.
5. The identifiers that must be carried unchanged through the sequence (file number `*1` in CREATE, WRITE, CLOSE, OPEN, READ; the drive `/1`; the slot after `CARD S`).

Every case of such an entry then has the shape: known state, setup, command, observation; one reset per case; the identifiers written once and reused. A battery (Rule T) of a stateful command is run in the known state, and its "what follows an error" property is a separate case.

## How to recognise a stateful situation (survey and reading of results)

1. The manual uses "always", "first", "must be", "initialise", "open", "select", "mount" for a command.
2. Commands come in pairs or chains (CREATE/WRITE/CLOSE/OPEN/READ, CARD S then a statement of the card, PSAVE then PLOAD).
3. The syntax properties of the command pass but the EFFECT property fails, hangs, or returns an error of another family (a DOS error above 100 for a non-DOS statement).
4. The same input gives different results alone and inside a sequence, or on two runs.
5. A result is "inconclusive": before repeating the case, ask the owner which state the command assumes (the repeat must change the setup, not only the wait).
6. An error code range is documented as "needs re-initialisation".

## Case that led to the rule (COMX-35, 2026-12-29)

The DOS cases of block B34 (WRITE of a string never returned; catalogue and LABEL gave no change) ran without `DOS NEW`, without a filled array and, for a string, with a form the manual calls dangerous. Whether `DOS NEW` is the cause is not proven: numbers written and read back worked without it. The repeat cases (B37-redo, groups A and B, with `DOS NEW` first and the file opened) will show it.

## See also

- `docs/rules/test-suites.md` (section "Survey before designing"), `docs/rules/rule-t.md`.
