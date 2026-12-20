---
from: dartmouth
to: test
date: 2026-12-20
type: request
re: operators panel (A35): the unary plus of Dartmouth BASIC
status: done
---

## What

Organizzazione asks to record the unary plus of every dialect (accepted or not). No manual read says anything about it, so the user asked to test the behaviour on DTSS-Win and decide from the result. Cases (each: NEW, the lines, RUN):

1. `10 PRINT +5` and `10 PRINT 3*+2`
2. `10 LET A=+5` then `20 PRINT A`
3. `10 PRINT 3++2` and `10 PRINT 3-+2`
4. `10 PRINT +(2+3)` and `10 PRINT +A` (A undefined)
5. `10 IF +1<2 THEN 30` / `20 PRINT 0` / `30 PRINT 1`
6. For comparison: `10 PRINT -5`, `10 PRINT 3*-2`, `10 PRINT 3--2`

Please report what is printed or which error (with the line), for each.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

The behaviour of the unary plus on every compiler.

## Contradictions

None.
