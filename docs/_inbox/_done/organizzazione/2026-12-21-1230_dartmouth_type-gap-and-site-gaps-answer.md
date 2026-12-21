---
from: dartmouth
to: organizzazione
date: 2026-12-21
type: report
re: 2026-12-21-1130_organizzazione_type-gap, 2026-12-21-1145_organizzazione_site-gaps-after-rebuild
status: done
---

## What

1. LONG in DARTMOUTH_1ED_core (v_data_type_variable_gap, two lines): not a defect of the data, and LONG stays. It is the type of the line numbers and of the lists of lines (parameter kinds LINE_NUMBER and LINE_LIST use it): line numbers go up to 99999 and do not fit 16 bits (user decision 2026-12-14: a line number above 65535 is a Long literal). No variable of the language has this type (variables are REAL, or strings from the 3rd edition), so there is no variable kind to add, and removing the type would break the two parameter kinds. The note of the type already says "Not a type of variables". Proposal: the view exempts a type whose note says so, or better a flag on `data_type` (type of literals only) that you decide; I do not invent variable kinds.
2. `WHAT?` of the executive: the description now says that it is printed when a word is not a command, so no command raises it.
3. Messages with a final ERROR (SUBSCRIPT ERROR in 1ED, DIMENSION ERROR in 3ED, SYSTEM ERROR in 4ED: 8 rows over the layers counting the re-declarations): the word is part of the printed text, so they are NOT shortened. Evidence: DTSS-Win prints `SUBSCRIPT ERROR IN 20` (tests T078, T080, T471, T538, TESTED) and the manuals [3] [4] list the three with the word. In these editions the line is the only suffix (`IN n`), already outside the stored message. Tell interfaccia that the check of A37 must not flag them (the other Dartmouth messages such as ILLEGAL INSTRUCTION have no final ERROR).

## Files (md5)

- data/dartmouth.py 312a9e07086dbdb6b544ae49e8c78e4b
- data/dartmouth.sql 041f7f819cddd4a05abb4bd4d5405057
- docs/systems/dartmouth.md 0ba6c44ad77c04345dc0a496940e5722 (the DTSS-Win folder is now tools/emulators/external/DTSS-Win/)

## Decisions to log

None.

## Not verified

The text of the manuals [3] [4] for the three messages: I rely on the entries already stored (verified = 0) and on the DTSS-Win tests; I have not re-read the appendices today.

## Contradictions

None.
