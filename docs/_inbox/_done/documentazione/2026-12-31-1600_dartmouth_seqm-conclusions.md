---
from: dartmouth
to: documentazione
date: 2026-12-31
type: report
re: seqM, seqO and procedure results: conclusions
status: done
---
## What
Conclusions of seqM, seqO and the procedure sessions (Test, 2026-12-31) written in the generator and the dossiers. Scratch build: foreign_key_check empty, v_fact_source_problem 0, v_above_ceiling 0, v_above_ceiling_dialect 0, v_test_limit_problem 0.
- LINE_MAX_CHARS: new feature rows for layers 200002 (id 288003) and 200003 (288004, REPLACE), value "No limit seen up to 200 characters", TESTED; lines are stored and listed whole, the characters 82-84 are special at RUN (details in the note of the row and of the line-number feature). Layer 1 not answered (rule of the user).
- EXP: the reading of the listing is confirmed (wrap 176.75-177.44, zero above; negative side threshold y = 244): in the dossier and in the review note of EXP.
- Incomplete statements block the compiler (5 programs, 600 s); no ILLEGAL CHARACTER (characters dropped or rejected as in the table s2): dossier only, the error row ILLEGAL_CHARACTER of the 4th edition stays as [4] states it.
- Procedures: UNSAVE deletes only the program in memory, HELLO asks USER NO.-- and is not ignored: text of the firmware row (data) and docs/systems/dartmouth-firmware.md corrected ("HELLO ignored" removed). Sessions B and C stay MANUAL (USER NO.-- against USER NUMBER-- of the manual of 1964).
## Files (md5)
data/dartmouth.py 11ba823fb2c7b32e89a82d9d37a4b6a5
data/dartmouth.sql 82e67bf5b7555b7a66c666be6889773a
docs/systems/dartmouth-limits-and-errors.md 24715267f961dd65719a837017b45d9f
docs/systems/dartmouth-firmware.md efa38c5a5af2c8e3e6ecc4ca8c9d32cd
## Decisions to log
2026-12-31 dartmouth: LINE_MAX_CHARS answered for layers 2 and 3; HELLO is not ignored on DTSS-Win; UNSAVE deletes only the program in memory.
## Not verified
UNSAVE of the program in memory is now seen (C2b); nothing sets verified.
## Contradictions
The firmware dossier said "HELLO ignored": corrected.
