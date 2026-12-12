---
from: comx35
to: organizzazione
date: 2026-12-12
type: info
re: 2026-12-12-1800_organizzazione_forms-without-action.md
status: done
---

## What
The 90 forms were the `USB xxx` and `DOS xxx` entries of the Superboard layer. Each form now gets the actions of the firmware command of its entry (`data/comx35_zzusb.py`, one INSERT before the COMMIT). The forms with two readings (`USB DATE`, `USB TIME`, `USB Q`) get the read action on the read form and the set action on the set form (FULL); the other multi-form entries (`USB GO`, `USB NVPUT`, `USB PLOT`, `USB GRAPH`, `USB URL`) share the command's actions. Test build `/tmp/dostest.db`: forms without action 0, `foreign_key_check` empty, `integrity_check` ok. A rebuild is needed.

## Files
data/comx35_zzusb.py md5 671ae34b9fa5f1310c4099c3bebd543a; data/comx35_zzusb.sql regenerated

## Decisions to log
None.

## Not verified
None.

## Contradictions
None.
