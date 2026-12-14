---
from: interfaccia
to: organizzazione
date: 2026-12-14
type: report
re: 2026-12-14-1320_organizzazione_site-check.md
status: done
---

## What

`python tests/site_rules.py` on the real site built at 11:55: 343 violations. None is a defect of the site code; all are data (blocks: 100000 FX-700P, 200000 Dartmouth, 300000 Apple I, 400000 Altair, 500000 COMX-35 with its sub-blocks).

| Rule | Count | By block | What | Of whom |
|---|---|---|---|---|
| A11 | 239 | 500000: 185, 300000: 19, 200000: 14, 400000: 11, 100000: 10 | errors not recorded: no `entry_error` and `entry.no_errors` = 0 | each system chat (mark `no_errors` where the statement cannot give errors) |
| A14 | 35 | 500000: 35 | notes too technical: 29 "in a program as a CALL/USR of the handler of the word (INFERRED...)", 2 "[30]; the program has its own handler...", 4 about error 29, bank m, WHO, receive routine | COMX-35 |
| A17 | 44 | 300000: 38, 200000: 4, 500000: 2 | 32 captions that are only a source reference (description missing), 9 captions without a full stop (FOR-TO-STEP 200038/200112, LET 300009, POKE 300063, eq 300035, hash 300036, slash 300032: the description ends with the reference [n] and no full stop), CARD 571000 two examples with the same code, DOS 551000 a form without example | Apple I, Dartmouth, COMX-35 |
| A18 | 4 | 300000: 4 | source page missing: INP 300026, OUT 300016, SIGN 300025, caret 300034 | Apple I |
| A21 | 5 | 400000: 4, 300000: 1 | operator without precedence: eq 400039, gt 400040, lt 400038, plus 400088 (Altair), Substring 300046 (Apple I) | Altair, Apple I |
| A8 | 1 | 500000 | STRS 501057: the manual is cited without a reference [n] | COMX-35 |
| G8 | 10 | machine COMX35 | the same key written in two ways (A/a, B/b, C/c, D/d, E/e, J/j, K/k, L/l, S/s, T/t) in the UI of the Superboard monitors | COMX-35 |
| G7 | 1 | machine COMX35 | "SHIFT" not marked as a key ([[SHIFT]]) 8 times | COMX-35 |
| M13 | 2 | machine COMX35 | fw-COMX35_SUPERBOARD_DMON and _MON have UI or General syntax but no commands: they are for a firmware with a pseudo-language | COMX-35 |
| M20 | 2 | machine COMX35 | titles "Superboard disk monitor (USB DMON)" and "Superboard monitor (USB MON)": capital letter missing on disk and monitor | COMX-35 |

No violation of A23 (Returns:), G13 (numbers of the references) and of the other rules.
The rules A23 and A12c on the monitor row run on the site code of 12:15, later than the build of 11:55: the monitor row appears at the next build; the 5 forms/procedures without `firmware_id` will show "firmware missing".

## Decisions to log

None.

## Not verified

The messages of the Altair, Dartmouth and FX-700P chats were not re-read: counts only.

## Contradictions

None.
