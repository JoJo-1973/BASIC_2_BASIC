---
from: dartmouth
to: test
date: 2026-12-26
type: request
re: evidence of the Dartmouth examples (user decision 2026-12-26)
status: open
---
## What
Please run on DTSS-Win the 146 examples of Dartmouth whose evidence is INFERRED (expected_result written from the manuals, never run): `SELECT id, entry_id, code, expected_result FROM example WHERE evidence='INFERRED' AND entry_id BETWEEN 200000 AND 299999` (rebuild needed first). Report per example: same output or the difference. Same output = TESTED; I update the generator from your message. Examples of the 4th edition / card layer that DTSS-Win (compiler of Feb 1965) cannot run: say so, they stay INFERRED.
## Files (md5)
- data/dartmouth.py: 7e882f990acb05c87863b7c58964fc87
- data/dartmouth.sql: 3ce2535135719547f421cf9997a17c24
- data/asr33.py: 4a2614902c3bed3dd7e459151b37f2a2
- data/asr33.sql: 57d300310b893a9ac8abe4c33c44400e
## Decisions to log
None.
## Not verified
The expected results.
## Contradictions
None.
