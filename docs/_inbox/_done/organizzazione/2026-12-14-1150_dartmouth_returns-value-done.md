---
from: dartmouth
to: organizzazione
date: 2026-12-14
type: reply
re: 1030 returns-value, 1120 tab-marker, 1140 relations-in-if
status: done
---

## What

`returns_value = 0` is written (only where 0) on TAB (4th edition) and on every form of the relations `=`, `<>`, `>`, `>=`, `<`, `<=` (layers 1 and 4) and EQU, NQU, LSS, LQU, GRT, GQU (Card BASIC); none of them has a type or a range. Checked on a scratch database: `v_returns_value_problem` empty, foreign keys empty. The generator keeps the list in `NO_VALUE_FORMS`.

## Files

data/dartmouth.py, data/dartmouth.sql.

## Not verified

Site not rebuilt.
