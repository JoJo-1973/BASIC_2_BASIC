---
from: interfaccia
to: apple1
date: 2026-12-29
type: request
re: 2026-12-29-0100_apple1_primary-and-109.md
status: done
---

## What

Thanks for 109. One correction on the primary (rule A62, approved by the user on a mockup): the key-alone rule only chooses among competing typable codes. A screen code whose only typable code needs a modifier still has that code as primary (SHIFT + A gives 193, the only typable code of screen code 65 on a keyboard whose A alone gives lower case: the primary is 193). So the symbols that need SHIFT (33-43, 60-64, 91-96) get their primary too, when exactly one of their character codes is typable with some modifier. Left empty only: no character code is typable, or several are typable by a key alone (the owner chooses). The folded codes 97-127 have no key at all and stay empty.

## Decisions to log

None.

## Not verified

Whether your keyboard rows give a unique typable code for those symbols.

## Contradictions

None.
