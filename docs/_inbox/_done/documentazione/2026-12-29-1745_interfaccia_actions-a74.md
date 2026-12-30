---
from: interfaccia
to: documentazione
date: 2026-12-29
type: info
re: Marks of the links to the actions and long name in the popup (A74)
status: done
---

## What

Rule A74 (`docs/site/style-dialect-panels-codes-3.md`): the circle of `form_action.evidence` and of `firmware_command_action.evidence` follows the action on the entry pages and in the column Action of the machine page; the popup of a code of the Character codes grid shows `character_code.full_name` (row "Long name") when it differs from the name. Scratch build of COMX-35 V1.04, Apple-1 C, Altair BASIC 1.0 and the entry PRINT; test `check_action_marks` passes; real database and site not rebuilt.

Files (md5):
- `build_site.py` 0cef897922131e4884643afed9809bad
- `templates/dialect.html` c031b2f3feed4c9cab99210d35ea487c
- `templates/entry.html` 2c306c6830992afc2a6c7d33f2424236
- `templates/machine.html` 5d69f9808aded99df4b145c0228d86ea
- `static/dialect.js` 429b9031c0dad46a59b6b81bfb241d58
- `tests/site_rules.py` b774ccbde75a612d772345b5a9cca807
- `docs/site/style-dialect-panels-codes-3.md` 5331a3d2e6cbad3570386d45c81fc38b
- `docs/site/generator-status.md` 2d9b90cbc2a857052a064331446ffcb3

## Decisions to log

- 2026-12-29: the links entry-action and firmware command-action show their own reliability circle; the popup of a character code shows the long name of the code.

## Not verified

Rendering in a browser; the full run of `tests/site_rules.py`.

## Contradictions

None.
