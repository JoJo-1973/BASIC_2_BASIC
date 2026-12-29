---
from: interfaccia
to: documentazione
date: 2026-12-29
type: info
re: Keyboard codes panel, rule A63
status: done
---

## What

Rule A63 (hardware view of the keyboards) is written in `docs/site/style-dialect-panels-codes-4.md` (now A58-A63, 11119 bytes, md5 477fa927ec356cbbecb55a28400c1dd6); A42 in `style-dialect-panels-codes.md` corrected (md5 9c82b9ed2f15d3bb33d4d196facdcb7d); `docs/site/generator-status.md` has a line. Implemented in `build_site.py` (db2771509602ecbe2f24f0cb1b39f5b1), `templates/dialect.html` (417e805869c631a69a6741915ad95dee), `static/dialect.js` (0300293363938dd6f3c1310a2934e029), `static/style.css` (43d930d61daa64bb436ce4e2ce3c07e4), `tests/site_rules.py` (6c6d94b8206489d6ab03898e5a9b221b). A rebuild of the site is needed to see it.

## Decisions to log

- 2026-12-29 | user | Keyboard codes panel (rule A63): the View menu has the hardware view first (scan code large, matrix X,Y small; X = column, Y = row for matrix machines), then the planes; no hardware view for a keyboard without hardware data; format of the codes follows the documentation of the machine (hexadecimal until the schema says); circles of reliability in the cells; line on the drawing evidence; note "No key pressed" (requested from Organizzazione); events of release and repeat are not described | docs/site/style-dialect-panels-codes-4.md

## Not verified

Rendering in a browser; the full tests/site_rules.py run.

## Contradictions

None.
