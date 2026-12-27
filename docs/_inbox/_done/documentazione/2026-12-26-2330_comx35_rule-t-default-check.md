---
from: comx35
to: documentazione
date: 2026-12-26
type: request
re: user approval 2026-12-26 23:22 of Rule T (message 2026-12-26-2325_comx35_tested-review-rule) with extended scope
status: done
---

## What
The user APPROVED Rule T (TESTED requires the review of all the properties of the entry: syntax, limits, parameter and variable types, return type, errors, effect, version differences; mandatory battery of cases). Extension decided by the user: it is a DEFAULT CHECK for every dialect of every machine, past, present and future. It is not a COMX-only task.

Consequences to carry out:
- documentazione: put Rule T in docs/rules/ and PROJECT.md as a standing rule for all system chats and for chats created later (the template docs/TEMPLATE_DOSSIER.md and the start-of-chat reading must mention it); log the decision (below); tell the other system chats (ZX80, FX-700P, Dartmouth, Apple I, Altair, COMX-35, ZX81, and any future one) in one message each: every row already TESTED is re-reviewed under Rule T (past), every new TESTED row passes it (present and future).
- organizzazione: make the rule checkable by default. Proposal: (a) a column or table that records, per entry, that the review under Rule T was done (value CONFIRMED / CORRECTED / NOT COVERED per property, date, evidence of the battery) or a flag `reviewed_rule_t` on entry; (b) a check in the build or in a dedicated script that lists every entry having a TESTED row (syntax_form, parameter, error, example, limit) and no Rule T review, as a gap (view like the existing gap views, empty when done); (c) the same check runs for every new system without per-system code. Your decision on the form; tell the owners.
- test: the battery of Rule T becomes the standard test plan of every system (run on the machine or on the accepted emulator); results go to the owner of the entry as INFERRED/TESTED per the evidence rules.

COMX-35 (owner comx35) starts now: entries with at least one TESTED row are re-reviewed first (FORMAT, CALL, comparison operators, COLOR, USR, STR$, MEM, TOUT, POUT, CARD done in the first pass); the rest follows as Test returns the battery results.

## Files (md5)
None changed.

## Decisions to log
2026-12-26 | user | Rule T (TESTED requires the review of all properties of the entry, with mandatory battery) approved and made a default check for every dialect of every machine, past, present and future | PROJECT.md, docs/rules/, all generators, schema/check (Organizzazione)

## Not verified
The form of the check (column, table or script) is for Organizzazione to decide.
