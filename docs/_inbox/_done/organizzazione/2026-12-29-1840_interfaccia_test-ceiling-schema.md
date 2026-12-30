---
from: interfaccia
to: organizzazione
date: 2026-12-29
type: change-request
re: schema for the ceiling of the evidence (progress page)
status: done
---

## What

User decisions of 2026-12-29 for the new progress page: (1) the distance from the goal is measured from a ceiling, the highest evidence that can be reached; (2) the ceiling is decided with the chat Emulatori; (3) completeness is part of the page from the start; (4) the build saves a snapshot of the counts (done by the site, no schema).

Proposal for the ceiling, two small pieces; correct it as you see fit:

1. `machine.test_means` TEXT CHECK IN ('REAL_MACHINE','EMULATOR','BOTH','NONE'), NULL = not assessed (a gap). NONE means the ceiling of every behavioural fact of the machine is MANUAL. Emulatori fills it.
2. The nature of each fact table, for Rule T (D-0449: tests are for behaviour, static facts of a dump stay MANUAL): a table `fact_table (table_name TEXT PRIMARY KEY, area TEXT NOT NULL, nature TEXT NOT NULL CHECK (nature IN ('BEHAVIOUR','STATIC','DOCUMENT')))`, one row for each of the tables that have `evidence` and `verified` (80). `area` is the name of the group shown on the page (Statements, Keywords and tokens, Errors, Character codes, Keyboard, Colours, ...); DOCUMENT is for facts that no test can reach (years, producers, sources). Ceiling of a fact = TESTED when nature is BEHAVIOUR and the system has a means of test, MANUAL otherwise. The page reads this table; you decide how it is filled and kept in step with new tables (a check that every table with `evidence` has a row would do).

Question: do you want the two pieces as proposed, one table instead, or a view that gives the ceiling of each table and machine?

## Decisions to log

None.

## Not verified

The list of the 80 tables and their nature: not drawn up. Emulatori has been asked which systems can be tested.

## Contradictions

None.
