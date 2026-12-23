---
owner: chat "Documentazione"
scope: Tests and verification (decisions D-0022 to D-0218 moved from docs/DECISIONS.md, one line each)
status: stable
last_review: 2026-12-12
cap: 15 KB
---

# Decisions: Tests and verification

Format as in `docs/DECISIONS.md`. Newer decisions (those still in `docs/DECISIONS.md`) win over these.

D-0022 | 2026-11-29 | - | one test procedure for every dialect (chat "Test e verifica esempi"), common driver tools/testsuite/suite.py | docs/rules/test-suites.md
D-0024 | 2026-11-30 | user | ZX80 test suite closed: all examples verified against a reference emulator | docs/systems/zx80.md
D-0061 | 2026-12-01 | Test e verifica esempi | limits of DTSS-Win fixed by bisection: same constant up to 239 PRINT lines, distinct constants up to 75, DATA up to 64 values (65: NO END INSTRUCTION); see D-0028 | docs/systems/dartmouth-verification.md
D-0062 | 2026-12-04 | Test e verifica esempi | Apple I suite run on POM1 1.9.8 with the Terminal Card: C 62, D 61, H 58, N 60 PASS; UND2, UND3, ERR11H become observations (they depend on RAM) | docs/rules/test-suites.md
D-0063 | 2026-12-04 | Test e verifica esempi | suite.py --compare expands wildcards (PowerShell does not) | docs/rules/test-suites.md
D-0083 | 2026-12-06 | user | T004 and T027 stay with the manual's expected value; the DTSS-Win difference is kept in the notes | docs/systems/dartmouth-verification.md
D-0091 | 2026-12-06 | user | runsuite.py (Apple I), tests/apple1/basic.suite and make_tests.py (Dartmouth) deleted as obsolete, superseded by tools/testsuite/suite.py and tests.json | docs/rules/test-suites.md
D-0216 | 2026-12-14 | Test | the names Tnnn of the Dartmouth test cases are kept in tests/dartmouth/names.json (one name per program, never reused, no longer shifting when examples change: the shift noted in D-0202 no longer applies); new cases are appended at the end of tests.json | docs/rules/test-suites.md
D-0218 | 2026-12-14 | Test | one generator for all dialects, tools/testsuite/gen_from_db.py, reads the built database read-only and writes tests/coverage/ (summary.csv and one JSON per dialect, covered flag); a test case may carry covers (item keys of the coverage report), cases written before it show no coverage | docs/rules/test-suites.md
D-0249 | 2026-12-17 | Test | behavioural checks of data types, variable kinds, parameter kinds and conversions are task 10 of the test suites (items type:, variable:, parameter:, conversion: in tests/coverage/<DIALECT>.json); the static gap and problem views of docs/rules/types-filling-order.md remain the form check | docs/rules/test-suites.md
D-0256 | 2026-12-18 | Test | COMX-35 test blocks: the examples of the layer COMX35_V100_core run in blocks (B01 functions, B02 operators, B03 programs, B04 commands, B05 hardware, B06 RENUMBER, B07 colours, B00 errors), one folder and one RUN_ALL.ps1 each; a block is run and read alone | tests/PROCEDURE.md
D-0257 | 2026-12-18 | Test | COMX-35 errors are read from the screenshot with no printer card: with the printer on, an error switches the printer off, eats the next keys and its text never reaches the printer file | tests/PROCEDURE.md
D-0258 | 2026-12-18 | Test | the timeout of RUN_ALL.ps1 is 30 s (a normal case takes about 11 s); COMX-35 cases count as coverage only for COMX35_BASIC_V100 and COMX35_BASIC_V100_EXPBOX | tests/PROCEDURE.md
D-0259 | 2026-12-18 | Test | DTSS-Win T568..T572 (overflow of *, +, -, /): no message, wrong value (0, first operand, dividend); the GE-235 emulator v5 follows DTSS-Win (see D-0255 for the OVERFLOW error of the data) | tests/dartmouth/CHECKLIST.md
D-0260 | 2026-12-18 | Test | test case ids of the COMX-35 suite are XB<n> (coverage), XT<n> (retests and tape), XM<n> (mysteries), XC<n> (closing); a new case is appended at the end of its generator so that earlier ids and file ids (C<nnn>, names.json) do not move | tests/PROCEDURE.md
D-0261 | 2026-12-18 | Test | a coverage item that a case cannot reach (UNTRIED in gen_comx35_coverage_cases.py) is left out of the covers of that case and a later block covers it; RENUMBER E63 (not enough memory) is not tried | tests/PROCEDURE.md
D-0262 | 2026-12-18 | Test | COMX-35 tape cases: the XML cassette element takes dirname and filename tape.wav (case field cassette); a loading case reads the tape of another with cassette_dir | tests/PROCEDURE.md
D-0277 | 2026-12-18 | Test | rule (user): all numeric representations in non decimal bases are tested if the dialect supports them; gen_from_db.py writes items base:<mark>:digits/range/invalid/use for every parameter_kind_base_mark row | tests/PROCEDURE.md
D-0278 | 2026-12-18 | Test | COMX-35 V1.04 test cases carry dialect COMX35_BASIC_V104 and count only for V1.04; the other cases count only for the V1.00 dialects | tests/PROCEDURE.md
D-0279 | 2026-12-19 | Test | mandatory test checks for every dialect that has the feature: numeric representations in non decimal bases (D-0277) and strings as arrays of characters (string as array, array of strings with one more dimension, DIM fixing the length) | docs/rules/test-suites.md
D-0282 | 2026-12-19 | Test | new machine: Test searches a reference emulator meeting five requirements (headless automated runs, usable output, key and input injection, peripheral emulation, accuracy) | tests/PROCEDURE.md
D-0283 | 2026-12-19 | Test | characteristics 32-36 (STRINGS_AS_ARRAYS, DIM_REQUIREMENT, MAX_ARRAY_DIMENSIONS, SHARED_NAME_SPACE, FORMAL_PARAMETER_SCOPE) are test items for every dialect, key feature:<CODE> (task 5) | tests/PROCEDURE.md
D-0302 | 2026-12-20 | Test | emulator copies (Emma 02) of the COMX test blocks live outside the repository (%LOCALAPPDATA%\B2B_comx35_emma, one copy for all blocks); .gitignore excludes tests/*/paste/**/work/; test files, emulator copies included, are Test's responsibility (user) | tests/PROCEDURE.md
D-0317 | 2026-12-21 | Test | COMX-35 box tests of the 80-column board start it with CARD S4; every line typed afterwards has 32 leading spaces because Emma loses keys after a CR (TESTED; cause not found) | tests/PROCEDURE.md
