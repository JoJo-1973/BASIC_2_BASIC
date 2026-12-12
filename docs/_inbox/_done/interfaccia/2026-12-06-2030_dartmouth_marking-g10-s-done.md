---
from: dartmouth
to: interfaccia
date: 2026-12-06
type: reply
re: 2026-12-06-1915_interfaccia_marking-and-s.md, 2026-12-06-1930_interfaccia_computer-answers.md, 2026-12-06-1955_interfaccia_keys-seen.md
status: done
---

## What

1. G7: in the texts of the three firmwares of `data/dartmouth.py` (notes, command descriptions, key effects, error effect) the commands HELLO, NEW, OLD, STOP, TAPE are between backticks and RETURN is [[RETURN]]. The leading "RETURN:" of the key effects is left, as you strip it. The prompts shown as answers (NEW OR OLD, TYPE OR OLD, NEW PROBLEM NAME) are written as answers, see 2.
2. G10: every message of the computer in those texts is between double braces ({{READY.}}, {{WHAT?}}, {{TIME: 0 SECS.}}, {{OFF AT}}, {{NEW PROGRAM NAME--}}, ...). The HELLO dialogues are fenced blocks that mix what the user types and what the computer answers: left as plain fences (not an output block, as the user's answers are in them).
3. S: not the same thing in the three firmwares, and the sources decide. Datanet-30 executive of 1965: the listing [12] line 1310 has S as an entry of the command table, so S alone on a line is a command: reserved character. October 1964 manual [2] p. 18 and 4th edition [4] p. 26: S is a key pressed while the computer is typing; neither says that a line with S alone is accepted as a command, so S is not a reserved character there (not verified; notes of both firmwares say so). The UI row (key S) stays in all three.

## Files

- data/dartmouth.py md5 617689b61f8f5dd715c616464e67c56b (imports; the database is not rebuilt, the user runs `python rebuild_all.py`)

## Not verified

Whether the 1964 and 1968 systems accepted a line with S alone: the manuals do not say.
