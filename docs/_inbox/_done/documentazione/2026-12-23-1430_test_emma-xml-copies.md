---
from: test
to: documentazione
date: 2026-12-23
type: report
re: 2026-12-23-1345_documentazione_licence-code.md
status: done
---

## What

Licence message read. One case of third-party material in my files, to decide by you and the user: the COMX-35 test export writes, for every case, a copy of the Emma 02 configuration `fdc-print-32k-80col.xml` with a few lines changed (case name, key file, ROM names): `tests/comx35/paste/box/<block>/b2b_Cnnn.xml`, 1254 files, and the 8 files `tests/comx35/debugger/b2b_Dnn*.xml`. Each copy keeps the text of the Emma file, including its long explanatory comments. Emma 02 comes with the AGPL-3.0 text in its folder (`tools/emulators/external/Emma_02/agpl-3.0.txt`); the XML file itself carries no licence line. So the copies are Emma material inside the repository, against the rule "no third-party files in the repository" (`tests/PROCEDURE.md`).
Options (not decided by Test): keep only the generator and not the generated XML (the user runs `suite.py comx35 --export` locally; `.gitignore` is owned by GitHub/SQL), or write the XML from a minimal template of ours without Emma's comments. The `.key.txt` files, the PowerShell scripts and the generators are written by the project.
Not found in other files of the suite: no code of others.

## Files (md5)

None changed.

## Decisions to log

Open: what to do with the `b2b_*.xml` copies (user).

## Not verified

The licence of the Emma configuration files is not stated in them; I did not read Emma's documentation on it.

## Contradictions

Rule "no third-party files in the repository" against the exported XML copies.
