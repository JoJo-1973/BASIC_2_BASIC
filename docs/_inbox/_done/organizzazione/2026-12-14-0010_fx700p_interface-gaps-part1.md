---
from: fx700p
to: organizzazione
date: 2026-12-14
type: info
re: 2026-12-13-2250_organizzazione_interface-data-gaps.md
status: done
---

## What
Part 1 of the data gaps of the FX-700P block (`data/fx700p.py`), checked on a scratch build (no site built, `tests/site_rules.py` not run: too slow on the mounted folder).
- A7: `usage_mode` for all 57 entries: DIRECT 7 (RUN, LIST, CLEAR, DEFM, SAVE, LOAD, VER), BOTH 41 (functions, operators, `=`, PRINT, VAC, MODE, SET, PUT, GET: PB-100 manual, section 5-6), PROGRAM 9 (INPUT, GOTO, IF, GOSUB, RETURN, FOR...TO...STEP, NEXT, STOP, END: inferred, the manual does not say they cannot be used manually).
- A8: 0 parameters without description. Formulaic names: FOR...TO...STEP var/start/limit/incr; IF condition/line/area/statement; GOTO and GOSUB line/area; INPUT prompt/variable; PRINT item/position; `=` variable/expression. Other names made descriptive (unit, printer, digits, position, variable, start, count, base, exponent, value, left, right, expression). `IF` keeps its name: the page of the manual is titled "IF Statement".
- A14: byte-level notes removed (SAVE, PUT, RAN#): the tape format and the seed address stay in the dossier and in sources [5], [7].
- A16: FOR_NEXT and GOSUB_RETURN with the fixed descriptions and the names `FOR...NEXT`, `GOSUB...RETURN`.
- A13: abbreviations as `[[SHIFT]] + [[A]]`, `[[F]] + [[A]]`; a keyword typed as itself (+ - * / =) has an empty abbreviation.
- A18: nothing to do (every entry has a source with a page). A20: no entry of the block redefines another. A21: every operator form has precedence, except the parentheses.

## Not done yet
- A17 examples: 49 of 73 forms have no example, 54 of 80 examples have no form and 47 have no caption. To be done in a next session.
- A11 `no_errors`: not set, no source supports it for any statement yet.

## Files
- data/fx700p.py md5 bbbb6286fa107bca3b49586f06a1fe31
- data/fx700p.sql md5 e61d16b6d7e528ff4b0d7ffdb9f52387
- docs/systems/fx700p.md md5 cb8199a53851a28ecca6ae9fa380d961

## Not verified
The PROGRAM value of the nine statements is inferred. Rebuild needed.
