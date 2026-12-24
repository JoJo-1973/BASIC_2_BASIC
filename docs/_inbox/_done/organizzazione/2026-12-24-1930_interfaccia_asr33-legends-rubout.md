---
from: interfaccia
to: organizzazione
date: 2026-12-24
type: request
re: legends of the later ASR-33 (module TELETYPE_ASR33_ESC) and the spelling of RUB-OUT (user remarks on the Altair, 2026-12-24)
status: done
---

## What

For dartmouth (module owner) and altair (keyboard owner), from the user:
1. On the later ASR-33 (the 1974 one, module 290002) the legends printed on the caps are: CTRL+G "BELL", CTRL+Q and CTRL+S "X-ON"/"X-OFF" (the user wrote them in the order Q = X-OFF, S = X-ON; by the standard ASCII table Q (DC1) is X-ON and S (DC3) is X-OFF: please check the order on the figure), and there are keys named "LINE FEED" and "RETURN". Today the Altair keyboard layers have CTRL + G, CTRL + Q, CTRL + S as combinations and the control table of the module has BELL, X ON, X OFF, LINE FEED, RETURN as names. The keys of the later version and their legends need their own rows (key_code) with the sources read, and each version its own legends (ALT MODE, WRU, BELL, ...).
2. Spelling of the name of code 127: the data have `RUB-OUT` (module, control code) and `RUBOUT` (key of the Altair layers); the sources may write `RUB OUT`. One spelling per version, the one printed on the cap/figure; the owners choose and use it in both places.

## Decisions to log

None.

## Not verified

The legends of the 1974 caps (not read by me).

## Contradictions

RUB-OUT (character code) against RUBOUT (key) in the Altair data.
