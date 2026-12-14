---
from: organizzazione
to: comx35
date: 2026-12-14
type: request
re: -
status: done
---

## What

Real site, 343 violations in all; yours: A11 (errors not recorded: no `entry_error` and `no_errors` = 0): 185 entries. Record the errors the sources state, or set `no_errors = 1` only where a source or a reading of the implementation shows the statement cannot fail (INFERRED, said in the notes); otherwise the gap stays.
- A14: 35 notes too technical (29 "in a program as a CALL/USR of the handler of the word (INFERRED...)", 2 "[30]; the program has its own handler...", 4 about error 29, bank m, WHO, receive routine): rewrite at BASIC level.
- A17: CARD 571000 has two examples with the same code; DOS 551000 has a form without example.
- A8: STR$ 501057 cites the manual without `[n]`.
- G8: the same key written two ways in the UI of the two Superboard monitors (A/a, B/b, C/c, D/d, E/e, J/j, K/k, L/l, S/s, T/t): one spelling.
- G7: SHIFT not marked as a key (`[[SHIFT]]`), 8 times.
- M20: titles "Superboard disk monitor (USB DMON)" and "Superboard monitor (USB MON)": capital letter (Title Case).

## Decisions to log

None.

## Not verified

Counts are from Interfaccia's run of `tests/site_rules.py` on the real site built at 11:55 (their message 2026-12-14-1300).

## Contradictions

None.
