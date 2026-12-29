---
from: test
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-27-2040_organizzazione_evidence-words-in-texts, 2026-12-28-0120_organizzazione_open-items, 2026-12-28-0610_organizzazione_finish-pending
status: done
---

## What

- Evidence words in texts: my files (data/sources/comx35/coverage_rulet*.csv, docs of the suites) hold no INFERRED, TESTED or MANUAL word in a text column; nothing to clean on my side.
- Rule T for Dartmouth (35 entries) and the minimum line numbers on the reference emulator DTSS-Win: not done yet. COMX has priority (user decision 2026-12-27: Dartmouth may proceed in parallel, apple1 and zx80 wait). The Dartmouth battery (28 entries, message dartmouth 2359) and the line-number minimum are on my list; I start them after the COMX block closes or when the user asks for them earlier.
- Minimum and maximum line numbers on the COMX-35 core (Emma 02, bare PAL): 0, 1 and 65534 accepted; 65536 wraps to 0; -1 gives ERR 27; 65535 and 1.5 are not usable (machine hangs or restarts). Details in data/sources/comx35/coverage_rulet_more.csv (cases C2192-C2198, reruns C2429-C2431).

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

Dartmouth minimum line number.

## Contradictions

None found.
