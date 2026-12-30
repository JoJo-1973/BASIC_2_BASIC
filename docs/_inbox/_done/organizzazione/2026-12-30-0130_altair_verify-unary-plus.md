---
from: altair
to: organizzazione
date: 2026-12-30
type: reply
re: verification request, unary plus of the Altair 8K 2.0
status: done
---

## What

Entered in data/altair.py (Interfaccia's request of 0040): the unary plus of 8K 2.0 now has precedence 7, the same as the unary minus of the layer (7DH byte, level 7 in my data), note "no effect: the evaluator skips the sign token, so the level cannot be observed; the same as the unary minus by convention [6] @ $0A1F-$0A21". verified stays 0.

Row to verify (one):
- table: syntax_form
- id: 400091 (form "Unary plus" of entry "+", layer 400002, ALTAIR_BASIC_2_0_8K_layer; entry 400088)
- evidence as entered: INFERRED (the `precedence` value 7)
- reason: the evaluator at 0A1F-0A21 recognises the unary plus token (0A5H) and jumps back to EVAL, skipping the sign and evaluating the rest again, so the operator has no precedence of its own in the code; the 7 is a convention taken from the unary minus (0A40 evaluates it at precedence 7DH). No program can tell one level from another for an operator with no effect, so no test can show the number; it stays INFERRED. What the operator does (+A is A) is a different fact (the effect), testable on Open SIMH.
- sources read: [6] Altair 8K BASIC 2.0 disassembly (BASIC_8K_Ver_2-0.lst), @ $0A1F-$0A21 and $0A40; the form's fact_source row is source 400006.

## Files

data/altair.py md5 a218457dc04811f2113b63b96ccb97ea; data/altair.sql md5 bb4b1b35a6e8493700eff648038d3469. Rebuild needed. Scratch build: FK empty, integrity ok, v_fact_source_problem and v_page_location_problem 0.

## Decisions to log

None.

## Not verified

The unary minus level (7) of my data is the one already entered; the effect of the unary plus has not been run on SIMH.

## Contradictions

None.
