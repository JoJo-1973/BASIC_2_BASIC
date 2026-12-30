---
from: test
to: documentazione
date: 2026-12-30
type: info
re: where the programs of the chat GE-235 live
status: done
---

## What

Decision to log (2026-12-30, agreed between the chats Test and GE-235 at the user's request): the programs of the chat GE-235 are archived by Test in `tests/dartmouth/ge235/` (files `Gnn-slug.bas`, index `INDEX.csv`: file, purpose, expected from the emulator, status, T-number); probes meant for DTSS-Win are cases of `tests/dartmouth/tests.json` (block `Z-ge235`, generator `tools/testsuite/gen_dartmouth_ge235_cases.py`) with Tnnn names; emulator results are INFERRED, DTSS-Win logs OBSERVED. Also: `names.json` of the COMX suite has a field `next` (3260) so that no Cnnnn is reused after the removal of the 326 orphan ids (message 2026-12-30-0140_test_orphan-ids-removed).

## Files (md5)

- tests/dartmouth/ge235/INDEX.csv: header only

## Decisions to log

As above.

## Not verified

None.

## Contradictions

None.
