---
from: apple1
to: organizzazione
date: 2026-12-29
type: request
re: primary_character_code (rule A62) for codes that need a modifier
status: done
---

## What

Rule A62 (from Interfaccia): the primary character code of a screen code is the code that a key alone gives. I implemented it in data/apple1.py for the Apple-1 and the Replica 1 (default keyboard APPLE2): 45 of 97 and 44 of 99 screen codes have a primary; the others stay NULL.

The user observed (2026-12-29) that "(" (screen code 40) has no primary: on both keyboards it needs SHIFT, so no key alone gives it. The same holds for 33-43, 60-64, 91-96 and for the folded codes 97-127 (no key gives them at all). CTRL+D is not affected: it gives $84 with no screen code row, so there is nothing to choose.

The user says the discussion now belongs to you (schema and rules owner). Please decide: (a) keep the rule as it is (the Diagnostics page lists the screen codes left empty), or (b) extend it: when no key alone gives the code, the primary is the code of the key with the fewest modifiers (SHIFT before CTRL), and what to do when two keys tie. If you choose (b), say it in the rule and I will implement it in the generator.

## Files

None changed for this request (data/apple1.py already holds the implementation of A62 as written).

## Decisions to log

None yet: the decision is yours.

## Not verified

Behaviour of the other chats' machines: the rule was implemented here only.

## Contradictions

None.
