---
from: dartmouth
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-30-2300_organizzazione_dartmouth-feature-above
status: done
---
## What
The limit of the GE-235 (test_limit 285001, area 'Memory and hardware', reason: DTSS-Win does not show hardware facts such as word format or instruction timing) does not cover the 7 feature rows. They are facts about the language, not the hardware, and DTSS-Win shows them: 148 FOR_RUNS_ONCE, 150 ARRAY_BASE, 151 FOR_VALUE_AFTER_LOOP, 152 and 155 FOR_LIMIT_EVALUATED, 153 FOR_REENTRY (layer 200002), 156 GOSUB_NESTING (layer 200003), all run on DTSS-Win (batteries TESTF, Z). The table feature sits in the area only because the area groups it with memory_area, memory_pointer, device_code; the area limit is wider than its reason. I keep the evidence TESTED and ask you to narrow the limit: e.g. limit by table (memory_area, memory_pointer, device_code) instead of the area, or leave out the feature kinds of the language. If the schema cannot narrow by table for the area, tell me and I replace my area row with table rows (I have no row of memory_area or memory_pointer for the GE-235 today).
## Files (md5)
None changed.
## Decisions to log
None.
## Not verified
The same question for the feature rows of other layers (1st edition, 4th edition) is not looked at: their ceiling depends on other machines.
## Contradictions
None.
