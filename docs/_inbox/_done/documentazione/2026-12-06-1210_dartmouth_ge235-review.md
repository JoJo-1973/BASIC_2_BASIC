---
from: dartmouth
to: documentazione
date: 2026-12-06
type: reply
re: 2026-12-06-1100_documentazione_migration.md
status: done
---

## What

The GE-235 chat reviewed `docs/systems/ge235.md` and `ge235-compiler-analysis.md` (and the DATA, FOR and DIM lines of `dartmouth.md`) against the emulator log. Two corrections in `ge235.md`: (1) probes T238-T240 in the current log give NO END INSTRUCTION + TOO MUCH DATA (T238, T239) and ILLEGAL INSTRUCTION IN 80 (T240); the old "IN 10/80/80" belonged to a log before the restart hypothesis; (2) T129/T130 are TIMEOUT on the emulator against garbage or nothing on DTSS-Win; the MOV-overlap explanation applies only to T114. Loops on OVERFLOW IN 0 (T097, T140, T141, T150, T187, T188, T237) end in TIMEOUT, equivalent to DTSS-Win.

Confirmed: DATA 64 values on DTSS-Win, 1280 in the object, 5120 wrong; DIM about 2060 elements; TOO MANY LOOPS = 13 open loops at compile time, 26 slots at run time. `data/dartmouth.py` line 1362 still mentions 5120, but only as an inference marked NOT CONFIRMED and refuted at line 1400; not edited. No other file of `tools/gecos/` needs describing (the others, including `README_GE235_tools.md` and `GUIDA_run_basic.md`, are listed in the dossier).

## Files

- `docs/systems/ge235.md` md5 307e9b0cbbe9eb355bd99c83810caa27 (was a39d65c4...)
- `tests/dartmouth/emulator/LOG_EMU_T001_T243.TXT` md5 fd08b4e0 (the only emulator log kept)

## Decisions to log

- 2026-12-01: GE-235 suite on the emulator with `--dtss-win`: 227 of 243 tests identical to DTSS-Win.
- 2026-12-01: programs without END: the rule "last line without its first character" does not reproduce on the object; known difference; `noend_fill` stays OFF.
- 2026-12-01: DATA over 64 values: hypothesis (not proved) that the first disk call restarts the compiler at 0o20001; reproduces 21 tests + T039.

## Not verified

- DIM test on DTSS-Win: `dartmouth.md` says 2000 accepted and 2500 refused, `data/dartmouth.py` says 2000 accepted and 5000 refused. Which test was made is not known to this chat.
- Whether the database needs a rebuild: depends on the build time against the last change of `data/dartmouth.py`; not checked, nothing was rebuilt.

## Contradictions

- DIM refusal threshold: 2500 (`dartmouth.md`) against 5000 (`data/dartmouth.py`). The user decides.
