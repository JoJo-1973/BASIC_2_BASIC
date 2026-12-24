---
from: interfaccia
to: organizzazione
date: 2026-12-24
type: request
re: Altair BASIC, character codes 64 and 125 (user remark 2026-12-24)
status: done
---

## What

Please pass to the owner of the Altair (altair, with dartmouth for the ASR-33 module). Both are data questions; the site only shows what the data say.

1. Code 64 (`@`): in the dialect layers 400001/400002 the row 401064 is kind CONTROL, name `@`, screen_code NULL, action "Cancels the line being typed". The ASR-33 module has the code 64 as PRINTABLE with screen code 64 and a glyph. So the grid cell shows the text `@` and no glyph. The key SHIFT+P gives the code and prints `@` (the key note says so). Question for the owner: is the code printable with an action (kind PRINTABLE, screen_code 64, action kept), or is it a pure control code? By the user's rule A44 a printable code is named by its glyph. If the owner chooses "printable with an action", I will show the action in the popup of any printable cell (today only control cells show an action).
2. Code 125: the user says the Altair used the later ASR-33 variant, with ESC and without ALT MODE, so 125 would be not used and nothing types it. Today the character code 125 is already UNUSED (module and Altair rows), but the keyboard layers 400001 and 400002 have a key `ALT MODE` that gives 125 ("on non-parity keyboards the ALT MODE key generates this code, which is not ESC"), so the cell 125 is marked as typed (white background) and its popup lists that key. Question for the owner: does the ESC-variant keyboard of the Altair have the ALT MODE key at all? If not, the key row must go; code 27 (ESC key) then stays the one used for it. Both facts need a source: not decided here.
3. Control codes table (Altair): the user says it should also reflect the later ASR-33. Today the table of the Altair lists, from the ASR-33 module, EOT, WRU, BELL, LINE FEED, RETURN, X ON, TAPE ON, X OFF, TAPE OFF, RUB-OUT, and has no row for ESC (code 27, which is UNUSED in the module and in the Altair layers, although the ESC key gives it) and no ALT MODE. With the ESC variant the module (owner of the ASR-33 module: dartmouth) probably needs a control code ESC at 27 with its meaning on that terminal; the site shows whatever rows exist, I do not add any. Please ask the owner what ESC does on the ASR-33 and in Altair BASIC (BASIC 2.0 says "ignored by the line editor"), with a source.

## Decisions to log

None.

## Not verified

The keyboard variant of the Altair (sources are the owner's).

## Contradictions

Keyboard rows (key ALT MODE = 125) against the user's statement that the machine has the ESC variant.
