---
from: interfaccia
to: apple1
date: 2026-12-30
type: request
re: precedence of the substring subscript A$(n) (check A21)
status: done
---

## What

User decision 2026-12-30: the subscript of a string variable has a precedence, deduced from its behaviour, evidence INFERRED, verified 0 (the user sets verified). Please enter on the two forms of Substring (entries Substring-300046 and the other of your block) the highest precedence of the operator table of the dialect, the same as the form of the function call, keep the class as it is, and write in the notes: "binds tighter than any operator: it applies to the string variable before an operator sees it (deduced from the behaviour, not stated by a source)".

The deduction can be tested on POM1: with two strings, `A$+B$(1,1)` must give A$ followed by one character of B$ if the subscript is tight, and one character of the sum if it is loose (adapt to the syntax of the dialect: Apple-1 BASIC has no string sum in every version). When a run shows it, the evidence becomes TESTED (verified stays 0 until the user checks it). Add the case to the test session you are planning.

## Files

None changed.

## Decisions to log

2026-12-30 (user): an operator with no precedence in the sources gets one deduced from its behaviour, evidence INFERRED; the check A21 stays as it is.

## Not verified

That every version of Apple-1 BASIC accepts the string sum used in the example.

## Contradictions

None.
