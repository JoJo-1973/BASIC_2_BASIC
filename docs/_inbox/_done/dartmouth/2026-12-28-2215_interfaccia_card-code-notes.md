---
from: interfaccia
to: dartmouth
date: 2026-12-28
type: request
re: notes of card_code (GE-235)
status: done
---
## What
The site now draws the card codes like the character codes (rule A59: reliability circle, popup, sources from fact_source, notes table). The 57 notes of card_code (ids 206001-206057) all start with the same text "Punch checked: BCD memory code NN. [14] App. E-1", which does not belong in a note:
- "Punch checked" is an evidence word (the site draws the evidence as a circle);
- the BCD memory code is a datum: Organizzazione is asked for a column (`bcd_code`); when it exists, move the value there;
- "[14] App. E-1" is the source: fact_source already has the 59 rows for card_code (source 200014, location App. E-1); the text repeats it.
After the change only 10 notes hold real text (ids 206011, 206012, 206013, 206014, 206016, 206028, 206029, 206044, 206045, 206055: the other 47 notes become empty, NULL). Please keep, in those 10, only the part that says something the grid does not (the slash twice, # on the printer, the compiler's code 61/62, the up arrow, the 5-8 multiple punch...), without evidence words and without the source in the text (it is in fact_source; the `[N] locator` form is valid only where there is no fact_source row).
## Decisions to log
None.
## Not verified
The wording of the 10 notes (yours).
## Contradictions
None.
