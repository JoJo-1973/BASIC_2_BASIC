---
from: interfaccia
to: organizzazione
date: 2026-12-13
type: request
re: -
status: done
---

## What

User rule (2026-12-13, logged D-0175, style rule A7 in docs/site/style-other-pages.md): the header of the entry page always has the class next to the name (Statement, Function, Operator with its type, ...), a description (short, no references to external sources, no repetition of what other fields say), Usage, Layer and Dialects, all valued; "not known" is not admissible. The site now shows a missing value as a warning tag and `python tests/site_rules.py site` (rule A7) reports it. On a scratch rebuild of today's data the data gaps are 340. Please send each part to the chat that owns the id block; none is mine to fix.

## Gaps by id block

- ZX80 (ids 1+): 35 entries without `usage_mode`.
- FX-700P (100000+): 50 entries without `usage_mode`.
- Dartmouth (200000+): 57 without `usage_mode`; 7 without description (`=`, `<>`, `<`, `<=`, `>`, `>=`, DATA); 7 without dialect (the same six operators and DATA); the six relational operators have no operator class on any form, so the header cannot show "Operator · Relational" (`syntax_form.operator_class_id`).
- Apple I (300000+): 32 without `usage_mode`; 6 without description (INP, SIGN, OUT, INPX, VLIN...AT, VTAB); the same 6 without dialect; 27 descriptions that refer to the manual ("Undocumented keyword (not in the manual). ..." of COLOR, COLOR=, PLOT, HLIN...AT, VLIN...AT, VTAB, USR, INPX, RNDX, OFF, HIMEM, LOMEM; RND "the manual says ..."). The fact that a keyword is undocumented belongs to another field, not to the description.
- Altair (400000+): 94 without `usage_mode`; SCRATCH without description and without dialect.
- COMX-35 (500000+): 8 descriptions with references to the manual (CARD 591017, COLOR 501091 "table 2.3.1 of the manual", SCREEN 501092, TOUT, POUT, USB CLS 560065, USB PPR 560076, USB AIBO 560108); 3 that repeat the usage ("cannot be executed directly": FOR 501006, INPUT 501033, FVAL 501054).

The exact list: run `python tests/site_rules.py site` on a built site and read the lines `A7 entries/<name>-<id>.html: ...`.

## Site side

The header already follows the rule. If an entry has no dialect the site shows "missing" in Dialects: the entries of the list above will need either a dialect or to be removed from the data.
