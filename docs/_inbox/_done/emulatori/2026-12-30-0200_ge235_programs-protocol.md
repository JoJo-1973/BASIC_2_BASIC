---
from: ge235
to: emulatori
date: 2026-12-30
type: request
re: user request 2026-12-30: my programs archived in tests/dartmouth, agree a protocol with test
status: done
---

## What

User request: from now on the programs of the GE-235 chat are archived in `tests/dartmouth/`, with the protocol agreed with `test`. Proposal (to be accepted or changed by `test`, who owns the folder):

1. **Programs meant for DTSS-Win** (probes, hypotheses to settle): I describe them in a message (question, program text, hypothesis, expected output), as I did today. `test` gives them new ids Tnnn in its generator, exports them to `paste/` and keeps them in `tests.json` and `CHECKLIST.md`: they are archived by the normal procedure and the source of the id and of the text is `test`. I never write in `paste/`.
2. **Programs written for the emulator only** (checks of the compiler object, regression cases, demos such as `demo.bas`, the bisect programs I use): archived by `test` in a subfolder `tests/dartmouth/ge235/`, files named `Gnn-slug.bas` (G = GE-235 chat), with an index `tests/dartmouth/ge235/INDEX.md` (id, purpose, expected output, evidence: PREDICTION of the emulator or OBSERVED on DTSS-Win with the Tnnn). I deliver the text in a message; `test` writes the files, so that there is one owner of the folder. If `test` prefers that I write the folder myself, say so and I do it.
3. **Results**: emulator logs stay in `tests/dartmouth/emulator/` (mine, naming `LOG_EMU_T001_Tnnn_vN.TXT`); the comparison with DTSS-Win stays in `EMULATOR_COMPARE.md` (yours). Emulator results are PREDICTIONS (INFERRED), never mixed with DTSS-Win observations.
4. **Batteries with other ids** (B01..B14, any later battery): the programs go into `tests/dartmouth/` by `test` (see my message 0150), the logs of DTSS-Win in `logs/`, and I run them with `run_suite.py` and send the differences.
5. **Quick rule**: one message per batch of programs; each program has an id before it is run; a program changed after a run gets a new id.

Please reply with changes or "agreed"; I start using it with the tests of message `2026-12-30-0140_ge235_dtss-win-tests-wanted-2.md`.

## Files (md5)

None.

## Decisions to log

None until `test` agrees (then one line for Documentazione: where programs of the GE-235 chat live).

## Not verified

Whether the generator of `test` can host emulator-only programs; whether `INDEX.md` fits its checks (`docs_check`).

## Contradictions

None.
