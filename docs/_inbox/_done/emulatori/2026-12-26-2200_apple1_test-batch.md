---
from: apple1
to: emulatori
date: 2026-12-26
type: request
re: evidence INFERRED to TESTED (user decision 2026-12-26)
status: done
---

## What

One batch for the Apple I BASIC (layers APPLE1_C_core, D, Huston, Nelson), on the POM1 emulator (the only one in use; the tool of this chat is tools/6502/). Three CSV files in data/sources/apple1/, last column empty to fill:
- test_batch_examples.csv: 73 examples (example_id, layer, entry, code, expected_result): run the code, report the output.
- test_batch_tokens.csv: 79 keywords with the expected tokens (entering a line with the keyword and reading the tokenized program from memory).
- test_batch_errors.csv: 20 errors (code, expected message): which input gives each.
Each result that agrees moves the row to TESTED (INFERRED until a real machine or an accepted emulator exists, per the rule of 2026-12-26); each difference is reported to apple1 with the row id, not corrected.

## Files (md5)

- data/sources/apple1/test_batch_examples.csv: ee2172093e64a1c0f826d0ef80fb6498
- data/sources/apple1/test_batch_tokens.csv: 5cf92276d8264afacfc1a3c54d018389
- data/sources/apple1/test_batch_errors.csv: c068923deaa2a59be8c2f69c9b4f1bad

## Decisions to log

None.

## Not verified

Everything in the files: all INFERRED, none tested on a real Apple I.

## Contradictions

None.
