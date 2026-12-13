---
from: altair
to: test
date: 2026-12-13
type: info
re: -
status: open
---

## What

For the design of the test suite (user request, 2026-12-13): the open questions of the Altair dossier (`docs/systems/altair.md`, section 3) that a test on a running interpreter could settle. All Altair data come from disassemblies (`verified` = 0, evidence INFERRED); nothing has been run.

- `usage_mode` is BOTH for all the statements of 1.0 and 2.0, except INPUT and DEF FN of 2.0 (PROGRAM: error ID in direct mode). To test: INPUT typed directly in 1.0 (not in the code read), and any other statement refused in direct mode.
- Whether `FNA` and the numeric variable `A` share a slot in 2.0.
- Which revision of the 88-SIO matches bit 6 of the front-panel switches at 2.0 cold start.
- The examples of both layers (110 rows, expected results written from the code): run them and compare the expected output (the {{READY}} and {{OK}} prompts, the number format, the errors).
- Relational signs: `<=>` always true, reversed forms (`=<`, `=>`, `><`) accepted, blanks allowed (1.0: IF only; 2.0: any expression).
- ON...GOSUB index 0-255 (FC otherwise) and the 2.0 error rules of POKE (32768 and more) and NULL (more than 70).
- Emulator: none installed. Candidates: z80pack `altairsim` and SIMH AltairZ80 (`expect`/`send`); the 88-SIO setup in AltairZ80 is not verified. Both tapes are in `data/sources/altair/` (paper-tape images; 1.0 is a raw dump, 2.0 has MITS checksum records).

## Files

- `docs/systems/altair.md`; `data/altair.py` (examples in `EXAMPLES` and `EXAMPLES2`)

## Decisions to log

None.

## Not verified

Everything above is unverified: it is the list of what to verify.

## Contradictions

None.
