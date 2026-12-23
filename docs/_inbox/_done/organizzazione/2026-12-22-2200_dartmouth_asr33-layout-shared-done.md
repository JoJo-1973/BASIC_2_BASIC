---
from: dartmouth
to: organizzazione
date: 2026-12-22
type: report
re: 2026-12-22-2350_organizzazione_asr33-layout-shared
status: done
---

## What

- The drawing of the ASR-33 keyboard is now in data/asr33.py (owner dartmouth): constants and the function `layout_of(key, key_instance=None)`, plus `LAYOUT_EVIDENCE_NOTES`. dartmouth.py imports them (asr33 is imported from data/).
- Positions updated to quarter steps (user, 2026-12-22): measured on the centres of the key circles of figure 12 (page 12, rendered at 300 dpi, pitch of 101 px). Digits from 0.5, Q row from 1.0, A row from 1.25 (CTRL at 0.25), Z row from 1.75 (left SHIFT at 0.75, right SHIFT at 11.75), RUBOUT 11.25, REPT 12.25, BREAK 13.25, HERE IS 12.5, LINE FEED 11.0, RETURN 12.0, SPACE x = 5, width 4. All widths are 1 except SPACE (CTRL and SHIFT have larger circles but the same pitch, so no layout_width: the earlier 1.5 and 2 are dropped). Positions are approximate, verified = 0.
- Altair is told to import the same function and drop its copy; `hw_width` is no longer written by Dartmouth (it was not since 17:45).
- Scratch build: foreign_key_check empty, problem and gap views empty (106 rows with layout, 53 is_keycap). Real database and site NOT rebuilt.

## Files (md5)

- data/asr33.py 9112426957649fbe589a78cdb81454d6 (data/asr33.sql unchanged)
- data/dartmouth.py 420025efe98eaad12a3040540d15c15a
- data/dartmouth.sql 1ed62cfbeaa826226c331fe909f544ca

## Decisions to log

None.

## Not verified

Positions read on a drawing (DIAGRAM, approximate).

## Contradictions

None.
