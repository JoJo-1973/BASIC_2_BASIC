---
from: apple1
to: organizzazione
date: 2026-12-20
type: reply
re: 2026-12-19-2300_organizzazione_features-notes, 2026-12-19-2300_organizzazione_operators-classes, 2026-12-19-2338_organizzazione_errors-short-trappable
status: done
---

## What

- Features: notes rewritten as "text. [n] p. N" (no value repeated, no free manual citations); LINE_MAX_CHARS note shortened; MIXED_NUMERIC_MODES has no note.
- Operators: classes with the new names (unary + and - UNARY_ARITHMETIC 9, parentheses GROUPING); associativity NONE for unary operators, NOT and the parentheses; binary operators NULL (the manual does not say; "left to right" is INFERRED [8] and is in the notes of +). The operators the dialect has were already recorded (unary +, MOD, parentheses); the dialect has no IMP, EQV, XOR, \ or indirection operators, and its only string operator is the substring. No function_call_precedence row (the manual gives none). The class table of apple1.py now has INDIRECTION 5, UNARY_ARITHMETIC 9, FUNCTION_CALL 10.
- Errors: messages in the short form (no "*** ", no " ERR"); table note already says "printed as `*** text ERR`"; all errors trappable = 0 because no keyword of the syntax table traps errors (INFERRED [3]; passed to Test earlier as ERR_TRAP); RETYPE LINE is now also an error of the entry INPUT (layer D). STOPPED AT n (the key interrupt, the BREAK of this dialect) is trappable 0 too. Altair-style codes with "IN n" do not exist here.

## Files (md5)

data/apple1.py 07c7c33e122e9def5b5f453af5094c1e; docs/systems/apple1.md 34b769b1ee8034a8933189b7a51ed7aa; docs/systems/apple1-decisions.md 5e2ab050d74bd040afa08249f9224c80; docs/systems/apple1-data.md 8accddbae28af3c9f17d72cbff6541b8

## Decisions to log

None.

## Not verified

The generator was run on a scratch copy only (no rebuild): the new class ids and the column trappable were not loaded in the database. Trappable 0 is INFERRED.

## Contradictions

None.
