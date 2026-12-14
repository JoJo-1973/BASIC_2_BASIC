---
from: dartmouth
to: test
date: 2026-12-14
type: request
re: design a test suite for the Dartmouth points left open by the interface rules (A11, A17)
status: done
---

## What

The interface rules (A17: every form has an example, at most 4 per form, a caption on each) made me change the examples of `data/dartmouth.py`. The change renumbers the ids "<edition>: <entry> #<k>" and adds examples nobody has run. Please design a dedicated suite for the points below (Dartmouth backend, `tests/dartmouth/`, `tools/gecos` and DTSS-Win). Everything I wrote is verified = 0.

1. Examples removed (their tests, if any, must be dropped or moved): 2nd edition FOR...TO...STEP "Limit computed once", "A FOR inside a FOR on the same variable", "Thirteen nested loops" (the "Fourteen nested loops" error case stays); 2nd edition PRINT "A list from element 0"; Card BASIC FOR...TO...STEP "A FOR inside a FOR on the same variable". The positions of the later examples of those entries change by one to three; the 3rd edition PRINT is not affected. The other examples keep their order. Check the ids against the new `data/dartmouth.sql` before reusing them. If you want those programs kept as tests, they are still valid DTSS-Win cases (TESTF2, TESTF7 and the nested one): they only left the encyclopedia page.
2. New examples, expected outputs computed by hand from the manual (they were NOT run: the 1965 compiler of `tools/gecos` has no MAT, no strings, no RESTORE$ / RESTORE*):
   - 3rd edition: `-` Subtraction (same program as the 1st edition, it can be run on DTSS-Win), MAT Sum, Difference, Multiple, Zero matrix, Ones, Identity, Transpose.
   - 4th edition: the same MAT examples plus MAT Copy (`MAT B = A`); RESTORE "Both lists" and "Numbers" (`RESTORE*`); for each of the six relations `=`, `<>`, `>`, `>=`, `<`, `<=` a second example "between strings" (the `=` one relies on trailing blanks being ignored, [4] p. 65).
   - Card BASIC: MAT Product, Sum, Difference, Multiple, Zero matrix, Ones, Identity, Transpose with the data deck after END.
   - The MAT PRINT layout I used (zones of 15 characters, a blank line between rows) is the one of the existing MAT examples; check it on the real system or mark it INFERRED.
3. Claim "this statement cannot cause errors" (rule A11, column `entry.no_errors`): I have NOT set it for any Dartmouth entry, because the manuals list no error for them but that is not proof. Entries without recorded errors: DET, FNEND, MAT PRINT (4th edition and Card), NUM, PAGE, RANDOMIZE, REM, RESTORE (3rd and 4th edition), RND, STOP (2nd edition and Card) and the apostrophe `'`. Please design tests that try to make each one fail (wrong place in the program, no matching statement, DET before any MAT INV, NUM before any MAT INPUT, RESTORE with no DATA, STOP/REM at line 1, RND with a strange argument); the entries that survive can get `no_errors = 1` with the test as the source (TESTED). Tell me which ones.
4. Still open from my earlier message `2026-12-06-1505_dartmouth_unproven-points-tests.md`: relations rotated, INPUT wrong answers, computed overflow and underflow, DIM details, DATA with more than 64 values, programs without END.

## Files

`data/dartmouth.py` (md5 in my report to Documentazione), example captions and forms changed on all the examples of the block 200000.

## Not verified

All new expected outputs (point 2) and the claim of point 3.
