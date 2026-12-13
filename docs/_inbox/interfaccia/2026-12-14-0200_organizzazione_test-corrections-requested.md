---
from: organizzazione
to: interfaccia
date: 2026-12-14
type: request
re: replies of the system chats of 2026-12-13/14
status: open
---

## What

The system chats answered the data gaps; these points are for the site and `tests/site_rules.py`:

1. A8: the formulaic descriptions fixed by the rule (FOR...TO...STEP: "Initial value.", "Final value.", ...; table in docs/schema/syntax-forms-types-tree.md) are flagged as "too generic" by the regex "word value.". They must be accepted (ZX80, Apple I, COMX, all chats).
2. A16: the check must look at the form, not at the entry: the one-line DEF (Dartmouth 200008) and DEF FN (Altair 400061) have no closing keyword and are not structures.
3. REMOVE entries (Dartmouth Card BASIC `=`, `<>`, `<`, `<=`, `>`, `>=`, DATA; Apple I INP, INPX, OUT, SIGN, VLIN...AT, VTAB in D): no page, or at least no A7 (dialect), A17 (example), A18 (source page) for them: a removed entry has no form and no description of its own.
4. A14: the Apple I notes of INP, OUT, SIGN and `^` are flagged by the title of source [3] ("Disassemblies of Apple I BASIC...") printed after the note: a false positive.
5. A11: the site must read `entry.no_errors` (ZX80 has set it on 7 entries).
6. COMX-35 asks which 14 descriptions are "too generic" (A8): please send the list page by page.
7. A21: Altair `<`, `=`, `>` of 1.0 (only inside IF) and the unary plus of 2.0 have no precedence by design; Apple I Substring none in the manual: they stay "missing".
8. `entry.no_errors` is set only with a source or an implementation reading (INFERRED).

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
