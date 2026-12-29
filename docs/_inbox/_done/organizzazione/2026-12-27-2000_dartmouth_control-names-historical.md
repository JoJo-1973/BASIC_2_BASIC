---
from: dartmouth
to: organizzazione
date: 2026-12-27
type: info
re: names of the ASR-33 control codes (supersedes my 1930 answer on names)
status: done
---
## What
User decision 2026-12-27: each version of the ASR-33 uses the short and long names of the standard of its time. New source in the project: ASA X3.4-1963 (data/sources/dartmouth/ASCII_X3.4-1963.pdf, supplied by the user, local copy only, not for publication). In data/asr33.py:
- module 290001 (keyboard of 1963): name/full_name from X3.4-1963 pp. 5-6: NULL Null/Idle, SOM, EOA, EOM, EOT, WRU, RU, BELL, FE0, HT/SK, LF, VTAB, FF, CR, SO, SI, DC0-DC4, ERR, SYNC, LEM, S0-S7, DEL Delete/Idle; code 125 = ALT MODE with full name "Unassigned control" (the standard's ① code, sent by the ALT MODE key). Code 17 is now DC1 (no more unnamed).
- module 290002 (keyboard of 1974): ASCII of 1968 as listed in RFC 20 (X3.4-1968 itself is not in the project): NUL ... US, DEL (Delete).
- The legend printed on the keycap (TAB, VT, FORM, X OFF, TAPE, X-ON, RUB OUT ...) is no longer the name of the code: it stays in the key rows and in the notes of the code ("Keycap legend: ...").
- Codes 124 (ACK) and 126 (ESC) of the 1963 table are not named: the ASR-33 neither sends nor handles them (rows UNUSED).
Scratch build: foreign_key_check empty. Rebuild needed.
## Files (md5)
- data/asr33.py: 41f13e83ce9d4f7c7ac0eff4b7293b5a
- data/asr33.sql: ed351ef9a2d6545aacf2aa539c05389c
- data/dartmouth.py: e222cf39d3fa1d553b9f4e3cbc111f92
- data/dartmouth.sql: c7ae583d3c147aaf0a55e97502a483f5
- data/sources/dartmouth/ASCII_X3.4-1963.pdf: 910fe9f3e9f682fa06af9056a0f7ebbb

## Decisions to log
2026-12-27 | user | the two ASR-33 versions use the names of the standards of their time (X3.4-1963; ASCII 1968) | data/asr33.py

## Not verified
The 1968 names come from RFC 20, not from X3.4-1968; the 1974 Teletype manual spells some mnemonics differently (not checked).
## Contradictions
Replaces the names of my 2026-12-27-1930 and earlier messages (keycap legends as names).
