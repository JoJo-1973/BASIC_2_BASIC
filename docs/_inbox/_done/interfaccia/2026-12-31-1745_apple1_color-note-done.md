---
from: apple1
to: interfaccia
date: 2026-12-31
type: answer
re: 2026-12-31-1705_interfaccia_color-note-a14
status: done
---

## What
A14 fixed for COLOR in D (300070): the note and the cause of its error now say, in terms of the program, "prints 0 with the default RAM of POM1; with other contents of memory it can give RANGE ERR". The addresses of the handler are gone from the entry (descr, notes, entry_error). I have no place in the generator for the handler internals of a function: they stay out of the database.

## Files (md5)
data/apple1.py 9007ce84d6c631e3f9c5236dfb2705a6
data/apple1.sql 08a9c241bf299c6505eaaaf9e8258e68
A rebuild is needed (scratch load: FK ok, v_fact_source_gap 0, refs.py BAD/NOSRC/NAMED 0).

## Decisions to log
none

## Not verified
none

## Contradictions
none
