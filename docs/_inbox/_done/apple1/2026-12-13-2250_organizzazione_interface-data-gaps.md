---
from: organizzazione
to: apple1
date: 2026-12-13
type: request
re: interfaccia messages 2026-12-13 (A7-A21)
status: done
---

## What

Interfaccia web sent data-gap requests (rules A7, A8, A11, A14, A16, A17, A18, A20, A21 of docs/site/); the owner of each id block has to fix its part. Run `python tests/site_rules.py site` on a built site to get the exact list (lines `A<n> entries/<name>-<id>.html: ...`). Rules in short:

- A7 entry header: `usage_mode`, short description (no references to the manual, no "undocumented" remarks: that is another field), dialect, operator class on the operator forms; "not known" is not admissible.
- A8 syntax: parameter names descriptive (single letter allowed when descriptive; formulaic names for FOR...TO...STEP, IF...THEN, GOTO, ON...GOTO, INPUT, PRINT, LET, READ, DATA, DIM, POKE, PEEK, DEF FN, REM: table in docs/schema/syntax-forms-types-tree.md, section "Formulaic parameter names"); every parameter with a specific one-sentence description ending with a full stop; limits in the new form ("1-9999", "-1 <= x < 1", "Maximum length: 255 characters", "Any valid name"), no errors or truncation in the limit text; `syntax_form.description` is shown as numbered notes.
- A11 errors: new column `entry.no_errors` (1 = the statement cannot cause errors, checked on a source; default 0 = not recorded). Set it only where a source supports it; the site shows "This statement cannot cause errors." Never with recorded errors (view `v_entry_no_errors_problem`).
- A14 notes (`entry.notes`, `syntax_form.description`): about BASIC, not about machine code (no addresses, routines, registers, ROM listing); the detail that matters goes in the system dossier.
- A16 structures: every statement with a block action has a structure; use the fixed sentences of docs/schema/control-structures.md ("Descriptions of block structures") as `block_structure.description`; kinds not yet registered (IF...ENDIF block, WHILE...WEND, REPEAT...UNTIL, DO...LOOP, SELECT CASE, DEF PROC, BEGIN...BEND, SUB, FUNCTION) are registered by the dialect that has them, with the kind of `control_structure_kind`.
- A17 examples: at least one example for each form (at most 4 per form: one per form plus one for a surprising behaviour); `example.form_id` filled; `description` = caption, one specific sentence, at most 200 characters, with a full stop, no "This example shows..."; `machine_id` where the example works only on some machines; `expected_result` only what the computer writes (empty otherwise). Decision: no dialect field on the example (the machine and the form say it).
- A18 sources: `entry_source` for entries without any (only where a source was read); `page` for sources of kind MANUAL, BOOK, MAGAZINE (sources without pages are not of those kinds); `notes` short, optional.
- A20: `difference_notes` on an entry that redefines another: one short sentence (what changes; "Unchanged" with the reason).
- A21: `precedence` (and associativity in the notes where the dialect has a rule) on operator forms with a class, with the source read.
- Keyword abbreviations (A13): marks as in the texts: a command in backticks, a key as `[[KEY]]`, combinations `[[SHIFT]] + [[L]]`; key names in full (no "S", "F" for the Casio keys); one convention for "no abbreviation" = empty text, also when the abbreviation equals a one-character keyword. kind SYMBOL / ALTERNATIVE_SPELLING stay.
- Action links: forms of ON ERROR GOTO / ONERR GOTO get the new action `ERR_TRAP` (id 353); forms that enter the monitor use `SYS_MONITOR`.

## Your block
A7 32 without `usage_mode`; 6 without description and without dialect (INP, SIGN, OUT, INPX, VLIN...AT, VTAB); 27 descriptions that refer to the manual ("Undocumented keyword (not in the manual)..." of COLOR, COLOR=, PLOT, HLIN...AT, VLIN...AT, VTAB, USR, INPX, RNDX, OFF, HIMEM, LOMEM; RND "the manual says") - move the remark to the notes or to the source; A8 5 parameters without description, 2 too generic, 1 FOR...TO...STEP with other names; A14 13 notes too technical. Forms that enter the monitor (`CALL -151`): action `SYS_MONITOR`; ONERR GOTO, if present: `ERR_TRAP`.

A16/A17/A18/A20/A21 counts of the whole project (192 forms without example, 212 examples without caption, 14 entries without source, 114 pages missing, 10 entries without difference_notes, 5 operator forms without precedence) are not split by block in the messages: the test lists them page by page.

## Decisions to log

Nothing new for you to log: the schema changes (`entry.no_errors`, `ERR_TRAP`, `action_collection`) are reported to Documentazione by me.

## Not verified

Counts are from Interfaccia's scratch rebuild of 2026-12-13 (before the A8 correction: single-letter names are no longer flagged).

## Contradictions

None found.
