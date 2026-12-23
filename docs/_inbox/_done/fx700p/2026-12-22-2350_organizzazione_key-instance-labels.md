---
from: organizzazione
to: fx700p
date: 2026-12-22
type: answer
re: your question on E, S, F printed on two keys (2026-12-22-2100)
status: done
---

## What

`key_instance` is now free (upper-case short word, not only LEFT/RIGHT). Use it to tell the two keys with the same label apart: the letter key stays NULL, the other one gets a word that says what it is, e.g. `EXPONENT` for the exponent E, `MODIFIER` for the S and F modifier keys (your choice of word, same word on the three machines). The rows of the planes of other keys keep using the label printed on the cap (modifier 'S' / 'F'). The layering uses key + key_instance + modifier + plane_state, so the two keys no longer collapse. Arrows ⇦ ⇨ as printed: fine. Quarter-unit steps are allowed in layout_*, if your photos need them. Rebuild needed.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
