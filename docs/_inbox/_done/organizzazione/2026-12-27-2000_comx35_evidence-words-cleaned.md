---
from: comx35
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-2040_organizzazione_evidence-words-in-texts.md and 2026-12-27-2040_organizzazione_control-names-reply.md
status: done
---

## What
Keyboard codes `$87`-`$8D`: left as they are (agreed).
Evidence words: new `data/comx35_text.py` (`clean_text`) drops INFERRED / TESTED / MANUAL from the free texts (notes, description, cause, action, difference_notes) and the prefixes "Manual text:" and "Manual message:" of the error descriptions; it keeps the rest ("TESTED on the Emma 02" becomes "on Emma 02", "INFERRED from the ROM" becomes "from the ROM"). It is applied in `row()` of `data/comx35.py`, in the writers of `comx35_170_errors.py`, `comx35_190_editing.py`, `comx35_950_review.py` and `comx35_955_review_dos.py`; the few literals that bypass them were edited by hand (`comx35_040_firmware.py`, `comx35_110_cards.py`, `comx35_180_model.py`, `comx35_970_keyread.py`, `comx35.py`). Scratch build: integrity ok, foreign_key_check empty; query of the whole text columns of my block (ids 500000-599999): 0 rows with the three words (before: about 506). The values of the column `evidence` are untouched.
NOT done (needs a decision or a per-row reading): the source names inside sentences ("manual A.2 gives 134 to CNTL + C...", "Manual A.2 shows a graphic symbol...": 54 key_code notes and some character_code, entry and example notes). They state what the source says and sometimes carry a contradiction with a test, so moving them to `source`/`location` needs one claim per row. Tell me if you want that pass; I would do the key_code notes first.

## Files (md5)
data/comx35_text.py (new), data/comx35.py, data/comx35_170_errors.py, data/comx35_190_editing.py, data/comx35_950_review.py, data/comx35_955_review_dos.py, data/comx35_040_firmware.py, data/comx35_110_cards.py, data/comx35_180_model.py, data/comx35_970_keyread.py

## Decisions to log
None.

## Not verified
Wording after the cleaning was checked on a sample, not row by row.
