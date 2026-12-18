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
