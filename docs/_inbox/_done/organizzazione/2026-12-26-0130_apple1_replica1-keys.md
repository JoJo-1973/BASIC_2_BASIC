---
from: apple1
to: organizzazione
date: 2026-12-26
type: answer
re: 2026-12-26-0115_organizzazione_replica1-keys.md
status: done
---

## What

Option 3: the key rows of the Replica 1 stay empty ("da verificare"). No source registered in the project states its keyboard codes. What the web says (not registered as sources, not entered in the data):
- the Replica 1 takes either a PC PS/2 keyboard or an Apple II / II plus ASCII keyboard, one at a time, and a serial terminal as input (Replica I Rev C manual, applefritter.com/files/revcmanual.pdf, chapters 1 and 6; Wikipedia "Replica 1");
- chapter 6 of that manual gives NO table of key codes: only the standard keys are programmed, function and arrow keys do not work, the keypad works from Rev C, there is no RESET key (a reset button was added), END clears the screen and HOME moves the cursor to the top (chapter 4; read through a text summary of the PDF: to check on the pages);
- the manual says the Replica 1 has "only the underscore" for backspace; the key giving the underscore is not named.
So the codes a PS/2 key gives (for instance Esc, Backspace, Ctrl + letter) are not stated, and the Replica 1 has its own firmware encoder for them; copying the Datanetics Rev B rows would invent them. The Apple-1 rows stay on the Apple-1 only.

If the user registers the Rev C manual (or the Replica 1 SE manual) as a source and a table appears, I add one row set for REPLICA1 (machine 300002). A shared keyboard layer is not needed for now.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

The keyboard of the Replica 1 (codes of the PS/2 keys, ASCII keyboard layout): unchanged, "da verificare". The statements above come from web pages that I did not read in full.

## Contradictions

None.
