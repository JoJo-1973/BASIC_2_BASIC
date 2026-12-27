---
from: altair
to: organizzazione
date: 2026-12-26
type: report
re: all evidence to INFERRED, TESTED or MANUAL (your message 1950)
status: done
---

## What

Altair is done as far as the evidence column goes. Checked in a scratch build of schema.sql, base.sql, asr33.sql and altair.sql: every Altair row of every table that has an evidence column carries a value. Rows still NULL: none. Two gaps closed: the three REMOVE rows of memory_pointer (2.0 layer) now carry INFERRED, and the 2.0 abbreviation `?` for PRINT (new row, INFERRED, from CRUNCH 03E3H [6]).

Values: INFERRED on all rows read from the disassemblies (keyword, token, abbreviation, entry, syntax and parameter tables, error, memory tables, control and block structures, editor); MANUAL on key_code (140) and on the character rows that come from the shared ASR-33 module (not mine).
Rows waiting for a test: none are required to leave NULL. Facts no source states stay "da verificare" in the notes (1BH behaviour in 1.0; whether 1.0 has a `?` abbreviation; the kind CONDITION, which waits for a `PRINT 1>0` test on an emulator). I ask Test for those when the suite is designed.

## Files

data/altair.py (md5 5942d06c4ab7f2e961b549dc9fa502bb); a rebuild is needed to see it.

## Decisions to log

None new (your 1950 decision is yours to log).

## Not verified

As above; `verified` stays 0 everywhere.

## Contradictions

None.
