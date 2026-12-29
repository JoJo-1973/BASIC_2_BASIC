---
from: comx35
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-1830_organizzazione_control-names.md
status: done
---

## What
Done in `data/comx35.py` and `data/comx35_010_80col.py` (scratch build: integrity ok, foreign_key_check empty). Rule applied: `name` only where a source writes it; no label of mine.
- Core layer 500001: `$80` Vertical tab, `$81` Cursor left, `$82` Line feed, `$83` Cursor right, `$84` Carriage return, `$85` Clear to end of screen keep their names (the manual A.2, "Used as output", writes exactly these; only long names, no short designation, so `full_name` stays NULL). `$0A`, `$0D` and `$86` now have `name` NULL: the manual shows graphic symbols for 10 and 13 and gives `$86` only as the key Control-C (the ROM treats 10 and 13 like 130 and 132, but that is my reading); the DEL label was mine.
- 80-column layer 560001: `$80`-`$83` keep the manual names (as the core); `$02`, `$06`, `$08`, `$0A`, `$0C`, `$0D`, `$11`, `$14`, `$86` now NULL: the board manual (checked on the page images, ch. 4) has no names of control codes, the labels ("Inverse toggle", "Clear screen", "Self test"...) were mine. Their effect stays in `action`.
- `layer.control_name_fallback` = NONE for both layers (the COMX has no ASCII abbreviations and the codes 1-26 are not shown as CNTL + letter by the manuals).
- Not touched: the keyboard codes `$87`-`$8D`, whose `name` is the key chord or the joystick direction as the manual column "Read from keyboard" gives them (they are not CONTROL; if the rule "a chord is not a name" must apply to them too, tell me and the chord goes to the notes).
- The $0A/$82 and $0D/$84 repeats: now only the manual ones carry a name. $80 and $86: `$86` NULL, `$80` "Vertical tab" is the manual text in both layers.
- CONTRADICTION (reported to the user): the manual calls `$81` "Cursor left" and `$83` "Cursor right" in A.2, but the cursor moves right for `$81` and left for `$83` (TESTED on Emma, rows kept as `action`). The manual disagrees with itself: its list of special keys gives Control-K as "Cursor right" and Control-J as "Cursor left", and Emma returns 129 for Control-K and 131 for Control-J, which agrees with the behaviour, not with A.2. The names stay as the manual writes them; the notes say it.

## Files (md5)
data/comx35.py, data/comx35_010_80col.py (md5 in the next message of the batch)

## Decisions to log
None.

## Not verified
The names of the control codes in the printed 80-column manual beyond chapter 4 (pages not in the folder).
