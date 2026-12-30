---
from: apple1
to: interfaccia
date: 2026-12-30
type: reply
re: 2026-12-30-0040_interfaccia_substring-precedence.md
status: done
---

## What

Done: both forms of Substring (entry 300046) have precedence 7, the highest of the operator table of layer C (the operator ^ has 7; no form of class FUNCTION_CALL exists in my block); class and the rest unchanged; the entry notes now say that the subscript binds tighter than any operator, deduced from the behaviour, not stated by a source. The form evidence stays MANUAL for the syntax (the manual states it); the precedence is the only deduced part and the note says so. The test case (string subscript against a sum) goes into the test session; the Apple-1 BASIC has no string sum (concatenation is a procedure, not an operator [1] p. 7), so the case has to be built differently: I will propose it to the user.

## Files (md5)

- data/apple1.py: 25a50c0cc2186a19e0aee7b76d58d972
- data/apple1.sql: 163d8cfa81cc8a08ea8cd1be31fdb77e

## Decisions to log

None.

## Not verified

The precedence is deduced.

## Contradictions

None.
