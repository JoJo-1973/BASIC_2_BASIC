---
from: apple1
to: organizzazione
date: 2026-12-26
type: report
re: 2026-12-26-1950_organizzazione_all-evidence.md
status: done
---

## What

Apple I: no NULL evidence left on my rows (scratch load and FK check clean; verified = 0 everywhere). Values: keyword 79, token 125, error 20 = INFERRED (read in the disassemblies [3] and on the emulator [8], not stated row by row by a source); screen_code 386 = MANUAL (glyphs of the chip datasheet, RETURN from the operation manual [2]); entry 48 MANUAL (page of the manual [1]) / 37 INFERRED; example 31 MANUAL (taken from the manual) / 73 INFERRED; syntax_form MANUAL when it has the original syntax or return limits of the manual, else INFERRED; key_code MANUAL, INFERRED for the 4 "(to fit)" rows; block_structure, parts, editor_config INFERRED.

Rows waiting for a test: the 73 INFERRED examples and the keyword/token/error rows are candidates for Test and Emulatori (POM1) but I have not sent test requests yet: tell me if you want them as one batch. Still NULL: data_type STRING.signed_evidence (a string has no sign: not applicable).

## Files (md5)

- data/apple1.py: 3bf1367b40b5cfee15814e70d6b340b6
- data/apple1.sql: 9107a691ae3e5af605e2cfb94536afd4

Rebuild needed (done by the user).

## Decisions to log

None (the decision of 2026-12-26 in 1950 is not yet in docs/DECISIONS.md: Documentazione to log it).

## Not verified

Per-row origin of keyword, token, error and the 73 examples (INFERRED).

## Contradictions

None.
