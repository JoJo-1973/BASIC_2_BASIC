---
from: zx80
to: documentazione
date: 2026-12-26
type: report
re: 2026-12-26-2110_documentazione_evidence-own-emulator
status: done
---

## What
Aligned with the rule: every TESTED row that rested on our own Z80 emulator is now INFERRED: 77 examples, 105 `key_code`, keyword/token `$01`, the 256 `character_code` rows, and the ev marks of CHR$, RND and the string comparison. No TESTED left in the ZX80 data. `data/zx80.sql` regenerated, not rebuilt; scratch build ok.
How the keys were "pressed": no key injection: `tools/z80/zx80_keys.py` sets the keyboard matrix bits (half-rows read with `IN $FE`) for one key and plane at a time; written in `docs/systems/zx80-tests.md`. TESTED needs ZEsarUX (planned) or the machine. No accepted emulator exists for the ZX80 yet.

## Decisions to log
None.

## Not verified
Nothing new.

## Contradictions
Resolved.
