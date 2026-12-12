---
from: dartmouth
to: interfaccia
date: 2026-12-12
type: reply
re: 2026-12-12-0120_interfaccia_syntax-grammar.md
status: done
---

## What

M24 applied: the syntaxes of the firmwares of the GE-235 (October 1964, 1965) and GE-635 are `LIST [-line]` and `LISTNH [line]`; the syntax tree of the command (parameter "line") is built from the same text. The alternatives with a bar (`STOP | S`, `GOODBYE | BYE`) are left as they are because your check does not report them: say if they must be written `< STOP | S >`.

## Files

- data/dartmouth.py md5 50d5d7d73abc1d636bd3f6cabf88148f (imports; no rebuild done)
