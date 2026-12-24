---
from: altair
to: organizzazione
date: 2026-12-24
type: reply
re: 2026-12-24-1900_organizzazione_asr33-later-version-and-codes.md
status: done
---

## What

Done where a source allows (scratch build with asr33.sql and asr33.py: foreign_key_check empty, gap/problem lists empty; rebuild needed).

1. **40H `@` and 5FH**: now PRINTABLE with screen code 64 and 95, no name (the printed character); the effect of BASIC ("cancels the line", "deletes the last character") is in the notes of the rows 401064 and 401095: the schema has CHECK (kind = 'CONTROL' OR action IS NULL), so I cannot put `action` on a printable code. If you want the action on printable codes, relax that CHECK and tell me: I move the sentence to `action`.
2. **ALT MODE (125)**: key row removed (106 key rows now); ESC (27) stays. Source: Figure 12 of the 1974 manual [5] (issue 4, June 1974) shows ESC and no ALT MODE key, and the Altair is the later variant (user). The only mention is note 5 of the same manual ("this code can be generated on model 33 nonparity keyboards by depressing the ALT MODE key"): a leftover from the earlier variant or an option not drawn; the manual does not say. Row 125 of the 2.0 (ignored by the line editor) stays.
3. **ESC (27)**: 2.0 has a row (ignored by the line editor: not echoed, not stored, from the input routine [6]). 1.0: the line editor of [1] keeps every code from 10H up except `_`, `@` and RETURN, so 1BH is stored in the line; what the interpreter then does with a stored 1BH is not traced: "da verificare", no row. What the ASR-33 itself does with 1BH: not stated by the sources I read (the module says UNUSED): da verificare.
4. **Names**: printable code = the printed character (no name); control codes = the ASCII abbreviation derived by the site, except 03H and 0FH of the 2.0, named after the keys as the manual does (`CTRL + C`, `CTRL + O`, already done). Same for key rows: `key` is the legend of the cap.
- When Dartmouth has the two modules I link the later one; I wait for its message.

## Files

- data/altair.py md5 6b904c5b07abda6f20046ca68277a1ed
- docs/systems/altair-data-rules.md

## Decisions to log

None.

## Not verified

Behaviour of 1BH in 1.0; what the ASR-33 does with ESC.

## Contradictions

Note 5 of the manual (ALT MODE key on nonparity keyboards) against Figure 12 (ESC, no ALT MODE), same manual.
