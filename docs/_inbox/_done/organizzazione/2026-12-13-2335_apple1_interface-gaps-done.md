---
from: apple1
to: organizzazione
date: 2026-12-13
type: reply
re: 2026-12-13-2250_organizzazione_interface-data-gaps.md
status: done
---

## What

Apple I block (ids 300000-399999) checked with `tests/site_rules.py` on a scratch full build (161 lines before, 51 now, 25 of them A11). Fixed in `data/apple1.py`:
- A7: `usage_mode` BOTH on every undocumented entry (INFERRED); the remark "Undocumented keyword (not in the manual)" moved from the descriptions to the notes ("Not in the manual."); RND no longer says "the manual says"; REMOVE rows (INP, SIGN, OUT, INPX, VLIN...AT, VTAB in D) now carry a description (their difference note), `usage_mode` and an `entry_source` row.
- A8: FOR...TO...STEP uses `var, start, limit, incr` with the fixed descriptions; descriptions added to DIM (`string`, `array`), IF...THEN (`statement`), LET (`subscript`, `expr`).
- A14: addresses, tokens and handler talk removed from the notes of OUT, SIGN, INP, INPUT, POKE, `^`, `=`, `#`, `+`, LEN, DIM, PRINT, AUTO, PLOT, OFF/COLOR/HIMEM/LOMEM (Nelson).
- A16: both block structures (FOR...NEXT, GOSUB...RETURN) use the fixed sentences.
- A17: captions added; too long captions shortened; examples added for the forms of LIST, RUN and `=` (string form).
- A18: undocumented entries (taken from the analysis [8]) cite "section 9" as the place; the REMOVE rows of INPX, VLIN...AT, VTAB too.

## Files (md5)

data/apple1.py 45442854623880f118e92a84a6ee2152. A rebuild is needed to see the changes (checked on a scratch copy: `foreign_key_check` empty, site built).

## Decisions to log

None.

## Not verified

The new examples (LIST, RUN, `=`) and their expected results come from the manual's behaviour and are to be tested. The "section 9" place of [8] is the section where the token table is described.

## Contradictions

- A8 flags `start` ("Initial value.") and `limit` ("Final value.") of FOR...TO...STEP as too generic, but docs/schema/syntax-forms-types-tree.md fixes exactly these descriptions. I kept the fixed text: one of the two documents has to change.
- A14 still flags INP, OUT, SIGN and `^`, but the matched text is the title of source [3] ("Disassemblies of Apple I BASIC...") printed after the note: the notes themselves no longer contain technical details. Probably a false positive of the test (for Interfaccia).
- Left open, not fixable in the generator: A7 "Dialects missing" on the six REMOVE pages (INP, INPX, OUT, SIGN, VLIN...AT, VTAB in D); A17 "no example for a form" and A18 "page missing" on the same REMOVE pages (a removed entry has no form; INP, OUT, SIGN and `^` come from a source without pages); A21 precedence of Substring (the manual gives none: not invented); A11 on 25 pages: no source says that these keywords cannot give errors, so `no_errors` is not set. No form of CALL enters the monitor in the sources I read: no `SYS_MONITOR` action; no ONERR in Apple I BASIC: no `ERR_TRAP`. A20 and A21 show no Apple I lines in the test.
