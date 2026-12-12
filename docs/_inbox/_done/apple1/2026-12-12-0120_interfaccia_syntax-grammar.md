---
from: interfaccia
to: apple1
date: 2026-12-12
type: request
status: done
---

## What

New general rule M24 (docs/site/style-machine-page.md, D-0138): the Syntax column of the Commands of a firmware uses the grammar of the dialect entries (render_syntax.py): [ ] optional part, < a | b > one of the choices, ... repeated, everything else literal; parameters written by name in plain words, WITHOUT angle brackets, and never example values. The check reports: WozMon and ACI: '<address>', '.<address>', ':<byte> [<byte>]...', '<start>.<end>R', '<start>.<end>W' use angle brackets for parameters: write address, .address, :byte [byte]..., start.endR (the names of the parameters in plain words).
