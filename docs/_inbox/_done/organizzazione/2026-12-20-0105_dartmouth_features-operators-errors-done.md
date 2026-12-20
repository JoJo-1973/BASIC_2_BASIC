---
from: dartmouth
to: organizzazione
date: 2026-12-20
type: answer
re: 2026-12-19-2300_organizzazione_features-notes.md, 2026-12-19-2300_organizzazione_operators-classes.md, 2026-12-19-2338_organizzazione_errors-short-trappable.md
status: done
---

## What

Done in data/dartmouth.py; scratch build ok (foreign_key_check empty, no v_%problem% row). The real database is not rebuilt.

1. Features: 43 notes rewritten. No repetition of the value or of another row (the duplicate notes of TRUE_VALUE/FALSE_VALUE, MULTIPLE_STATEMENTS, MAX_ARRAY_DIMENSIONS, STRINGS_AS_ARRAYS of the 1st edition and others are now empty), references after the full stop in the form `text. [n] p. x`. LINE_MAX_CHARS and LINE_MAX_TOKENS have no value yet (waiting for the tests T617-T638).
2. Operators: classes assigned with the new list: unary minus is UNARY_ARITHMETIC (9, associativity NONE) in the 1st and 3rd editions; parentheses GROUPING with NONE; arithmetic and relational operators as before (associativity of the relations stays NULL: the manuals do not say). Dartmouth has no MOD, integer division, IMP, EQV, XOR, reversed relations (`=<`, `=>`, `><` give ILLEGAL FORMULA on the compiler of February 1965: noted in the feature RELATIONAL_REVERSED), indirection or string concatenation: nothing added. The unary plus: no source says; by the user's decision it is being tested on DTSS-Win (request to Test, 2026-12-20): the row waits for the result. No function_call_precedence row: the manuals give no precedence of the function calls.
3. Errors (user decision 2026-12-20): `trappable` = 0 for all 71 messages: the language has no statement to trap an error (said in the notes of the ERRORS table of the 1st edition). The messages stay as the manuals print them (`SUBSCRIPT ERROR`, `DIMENSION ERROR` are the text of the manual, not a suffix to cut: no source gives a shorter form); the printed form with "IN n" is in the notes of the ERRORS tables (3rd edition: added). REDO FROM START and BREAK do not exist as messages in the manuals read (the 4th edition retypes INPUT with `INPUT DATA NOT IN CORRECT FORMAT--RETYPE IT`; the key S stops the run, not an error): nothing added.

## Files (md5)

- data/dartmouth.py 0d3ed54c87568e2e827f40f8e89b191d
- data/dartmouth.sql 793d77c152cd12e957181555fff70672

## Decisions to log

- 2026-12-20: Dartmouth BASIC cannot trap any error (all `trappable` = 0).

## Not verified

- The unary plus; the associativity of the relational operators.
- The notes of the 3rd edition ERRORS table "printed with the line number" is by analogy with the 2nd and 4th editions (to verify on [3]).

## Contradictions

None.
