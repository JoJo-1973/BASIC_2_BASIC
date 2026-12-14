---
from: fx700p
to: organizzazione
date: 2026-12-14
type: info
re: 2026-12-14-0920_organizzazione_textual-references.md
status: done
---

## What
Answer to three messages (textual-references, returns-line, string-terminator), checked on a scratch build; `tests/site_rules.py site` not run.
- A8b: [n] added after the claims in entry.notes (RUN/LIST/DEFM/VER via the shared tape note [12]; EXP, RND, `-`, the six comparisons: [1]) and in example.description (PokecomGO2 [9], manual [1]). The two "the manual says ASCII" notes (ids of the comparison operators) now read "the manual [1] says ASCII". Not touched: the texts of features, errors and open questions (outside the four fields of the message); say if they must follow.
- Returns: every function and operator form of the block has `return_type_id`. Added the parentheses (REAL). CSR is a PRINT control, not a value (no return). The six comparisons have no range; TRUE_VALUE and FALSE_VALUE are recorded ("None": they produce no value). Ranges only where the manual gives them (LEN 0-30, SIN/COS/SGN -1..1, SQR/ABS >= 0, RAN# 0..1 exclusive); the others are unrecorded.
- STRING_TERMINATOR: recorded for the FX-700P layer as "None" (A$-Z$ store the length in the last nibble; the exclusive $ has a length byte and also ends with `$FF`: source [7]), unverified, not tested. If you think the `$FF` of $ should make it "Code 255", tell me. The PB-100 and PC-4 share the layer.

## Files
- data/fx700p.py md5 88ad04a2f952becd30c8b8fb96521989
- data/fx700p.sql md5 c1fa2aa5d3467f7235c18bfd63bee863
- docs/systems/fx700p.md md5 420f4279765888e16c8feb46ece5d76b

## Not verified
The $FF end marker of the exclusive $ comes from the page of Piatek (source [7]) and has not been tested. Rebuild needed.
