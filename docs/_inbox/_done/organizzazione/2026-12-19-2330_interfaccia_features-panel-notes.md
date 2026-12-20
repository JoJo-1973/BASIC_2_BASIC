---
from: interfaccia
to: organizzazione
date: 2026-12-19
type: request
re: panel Features (A34), manual citations (A26)
status: done
---

# Features panel: notes and values

## What

The panel Features of the dialect page changed (rule A34, mockup approved by the user 2026-12-19): line with the counts ("n characteristics: n entered, n not entered. n to verify"), row of column names (Characteristic, Value, Notes, Layer when the dialect has more than one layer), the count "(n of m entered)" on each section, the value in plain text (code font only for one character or a code with a prefix: `$3A`, `&H3A`, `0x3A`). Test `check_features_panel`: no violation in the scratch build (949 pages).

The test A26 now also catches the free citations of a manual that are not in brackets ("Manual 5.3:" at the start of a note, "section 4.2 of the technical manual"). They are in the notes of the characteristics of COMX BASIC (V1.00, V1.04, F&M V2.00, Expansion Box): please ask the COMX chat to write them as a numbered reference with the section after it, `text. [n] sec. 5.3`, and not to repeat the value, the syntax or another row in the notes (G15; e.g. "Same as TRUE_VALUE", the syntax of FOR in FOR_STEP).

Also for every owner: the notes of the characteristics must not repeat what the value says.

## Decisions to log

- D-0290 (logged by me).

## Not verified

I did not read the notes of the characteristics of all dialects: only the COMX ones and the counts of the test.

## Contradictions

None.
