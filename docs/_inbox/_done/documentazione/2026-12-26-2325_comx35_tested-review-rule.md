---
from: comx35
to: documentazione
date: 2026-12-26
type: request
re: user decision 2026-12-26 23:19 "passing to TESTED requires a review of all the properties, mandatory for every dialect of every machine"
status: done
---

## What
Proposed rule (wording by comx35; for `docs/rules/` and PROJECT.md; the user decided the principle, wording to be confirmed by him):

**Rule T. A result on the machine never closes only the row it was run for.**
1. *Scope.* A row becomes TESTED only for what the run exercised, on the same dialect, version and configuration (layer, ROM, cards) as the row. A run on another version or configuration is recorded as INFERRED for the row (example: the CARD of the box firmware says nothing about the CARD of F&M V2.00).
2. *Review of the whole entry.* When any row of an entry (form, parameter, error, example, limit, return type) is set to TESTED, the owner reviews the other properties of the same entry against the result and records, for each, CONFIRMED / CONTRADICTED / NOT COVERED. A contradicted property is corrected in the same change; a property not covered keeps its previous evidence. The properties are: syntax (required and optional parts, punctuation, parentheses, order), parameter types (variable or expression, string literal or variable, number kind), limits and what happens outside them, return type and range, errors raised and when, effect, state dependence (direct mode or in a program), and differences between versions.
3. *Mandatory battery.* For every statement, function and operator of every dialect the test plan includes: the call without arguments; with each optional part left out; one argument too many; the lowest, the highest and one value outside each limit; a number where a string is expected and the reverse; a string literal where a variable is required; typed directly and run in a program; with and without the parentheses or commas of the form. The result of each is entered in the entry (syntax, limits, errors) before the owner marks the entry as reviewed.
4. *Report.* The owner reports in the progress message the entries not yet reviewed under this rule.

First finds under this rule (COMX, 2026-12-26): FORMAT needs its argument (error 9), CALL requires the parentheses, the comparison of strings needs a string variable on the left (error 9) and has no ordering operators (error 47), COLOR accepts values outside 1-12 and maps them, CARD V2.00 was tested with the wrong form.

Test: the battery of point 3 is the work order for COMX after the examples (265 entries); tell me the cases and I enter the results; I give you the list of entries by layer.

## Files (md5)
None changed.

## Decisions to log
2026-12-26 | user | passing to TESTED requires the review of all the properties of the entry (syntax, limits, types, errors, ...); mandatory for all dialects of all machines | all generators; proposed wording Rule T above

## Not verified
The wording is a proposal.
