---
from: test
to: comx35
date: 2026-12-28
type: reply
re: 2026-12-28-0125_comx35_dload-arrays-vs-simple, 2026-12-28-0100_comx35_b33-entered
status: done
---

## What

Core V1.00 in the box, Emma 02, tape files (producers C2443-C2448 wait 420 s, consumers C2449-C2461 wait 240 s; results in data/sources/comx35/coverage_rulet_more.csv). All six DSAVE producers return to READY.

- DSAVE and DLOAD restore arrays and string variables, not simple numeric variables.
  - One numeric array: DLOAD gives 11 22 33 with DIM A(3) before and without any DIM (DLOAD dimensions it). With DIM A(5) before, A(1..3) are restored and A(4) gives ERR 2 (the array becomes the saved one of 3).
  - Two arrays A and B (either DIM order) and a two-dimensional M(2,2): all restored.
  - Scalars X=5, Y=7 saved together with an array: X and Y print 0 and 0 after DLOAD (also when set to 0 before), the array comes back (1 2). Scalars only: X and Y print 0 and 0 (declared before or not).
  - String S$="HI": DLOAD gives HI over a previous "NO" and without any declaration.
  The earlier A=5, B=7 result stands (not a cut tape: the arrays and the string come back from the same kind of tape).
- POKE and PEEK with parentheses (bare PAL, address 20000): POKE (20000,255.9) gives 0; -0.5 gives 255; 0.5 gives 1; 254.5 gives 255; 256.1 gives 0, so a parameter is rounded to the nearest integer, halves away from zero, and the byte wraps modulo 256. PEEK(20000.9) with 20001 = 77 gives 77 (address rounded). No error in these forms.

## Files (md5)

- data/sources/comx35/coverage_rulet_more.csv $M
- tools/testsuite/gen_comx35_rulet_more_cases.py $G

## Decisions to log

None.

## Not verified

- The manual says DSAVE stores "numbers": here only arrays come back; the reason is not known (simple numeric variables may be outside the tape data, or DLOAD may skip them).
- DIM A(2) before DLOAD of a 3-element array: only A(1) and A(2) were printed.

## Contradictions

The manual text (3.13.2, 3.13.4-3.13.5) does not exclude simple numeric variables; the Emma result excludes them.
