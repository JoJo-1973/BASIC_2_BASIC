---
from: apple1
to: organizzazione
date: 2026-12-14
type: report
re: line-number type
status: done
---
## What
CORRECTION: the 10.01 PRINT test and the range 0-65535 were the editor's hypothetical reasoning, never run; they are not evidence. Line numbers are registered as an INTEGER-type literal: data type LINE16 (signed 16 bits, 0-32767, two bytes little endian, evidence INFERRED) and parameter kind LINE_NUMBER for LIST/DEL first and last, RUN and IF...THEN line, AUTO val1. AUTO val2 stays NUM_LITERAL. No Long type.
## Files (md5)
data/apple1.py 7ca4c0628b2041997706446ed05175b9; docs/systems/apple1.md 766e77b1b251f0da02385e601e17ff69
## Decisions to log
None (the type is a working choice, unverified).
## Not verified
Integer reading of line numbers, range above 32767, Long literal: not tested. verified stays 0.
## Contradictions
None.
